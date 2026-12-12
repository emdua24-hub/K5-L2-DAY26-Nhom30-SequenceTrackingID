"""Chia task Day 26 cho cả nhóm trên server CVAT chung. Người có quyền admin trên server chạy một lần.

Chuẩn bị:
    pip install "cvat-sdk==2.82.0"

Chạy từ thư mục gốc repo:
    python tools/chia_task_cvat.py
    python tools/chia_task_cvat.py --tai-khoan 1=<username> 2=<username>

Script đọc họ tên, email, khúc frame trong TEAM.md rồi:
  1. Tạo tài khoản cho thành viên chưa có (tìm theo email) và in mật khẩu ngẫu nhiên ra màn hình.
  2. Tạo organization, thêm mọi người với vai trò maintainer để kiểm chéo được.
  3. Tạo mỗi người một task Phase 1 từ cvat/d26_nhom_backup.zip và giao đúng người.

Người chạy script là người số 4 (đổi bằng --toi). Ai đã có tài khoản bằng email khác thì khai bằng --tai-khoan.
Chạy lại không tạo trùng. Script không tạo hay sửa cuboid nào.
"""
import argparse
import getpass
import json
import secrets
import sys
import unicodedata
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BACKUP = ROOT / "cvat" / "d26_nhom_backup.zip"
ORG = "D26-Nhom30"


def khong_dau(s):
    s = unicodedata.normalize("NFD", s.replace("Đ", "D").replace("đ", "d"))
    return "".join(c for c in s if not unicodedata.combining(c))


def doc_team():
    """{stt: dict(ten, email, khuc, username, task)} từ bảng thành viên trong TEAM.md."""
    nhom = {}
    for line in (ROOT / "TEAM.md").read_text(encoding="utf-8-sig").splitlines():
        o = [c.strip() for c in line.strip().strip("|").split("|")]
        if line.startswith("|") and len(o) == 6 and o[0].isdigit():
            ten = khong_dau(o[1]).split()[-1]
            khuc = o[4].replace("–", "-")
            nhom[int(o[0])] = dict(ten=o[1], email=o[3].lower(), khuc=khuc,
                                   username=f"nhom30_{ten.lower()}", task=f"D26-P1-{o[0]}-{ten}-f{khuc}")
    return nhom


def dang_ky(server, username, email):
    mat_khau = secrets.token_urlsafe(12)
    body = json.dumps(dict(username=username, email=email, password1=mat_khau, password2=mat_khau)).encode()
    req = urllib.request.Request(f"{server}/api/auth/register", body, {"Content-Type": "application/json"})
    try:
        urllib.request.urlopen(req, timeout=30).close()
    except urllib.error.HTTPError as e:
        sys.exit(f"Không tạo được tài khoản {username} ({e.code}): {e.read().decode(errors='replace')[:400]}\n"
                 f"Tạo tay trong {server}/admin rồi chạy lại với --tai-khoan <STT>=<username>.")
    return mat_khau


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--server", default="http://185.193.66.24:9080")
    ap.add_argument("--toi", type=int, default=4, help="STT của người chạy script (mặc định 4)")
    ap.add_argument("--tai-khoan", nargs="*", default=[], metavar="STT=USERNAME", help="người đã có tài khoản")
    a = ap.parse_args()
    server = a.server.rstrip("/")
    nhom = doc_team()
    if sorted(nhom) != [1, 2, 3, 4]:
        ap.error(f"TEAM.md cần đủ STT 1-4, đang đọc được {sorted(nhom)}")
    if a.toi not in nhom:
        ap.error("--toi phải là STT từ 1 đến 4")
    co_san = {}
    for x in a.tai_khoan:
        k, _, u = x.partition("=")
        if not k.isdigit() or int(k) not in nhom or not u:
            ap.error(f"--tai-khoan sai: {x} (cần dạng 1=username)")
        co_san[int(k)] = u
    try:
        from cvat_sdk import make_client, models
        from cvat_sdk.core.helpers import get_paginated_collection
    except ImportError:
        sys.exit('Thiếu thư viện. Chạy: pip install "cvat-sdk==2.82.0"')

    admin = input(f"Username admin trên {server}: ").strip()
    with make_client(server, credentials=(admin, getpass.getpass("Mật khẩu (không hiện khi gõ): "))) as c:
        toi, _ = c.api_client.users_api.retrieve_self()
        if not toi.is_superuser:
            sys.exit(f"Tài khoản {admin} không có quyền admin.")
        co_san[a.toi] = toi.username

        def tat_ca_user():
            return get_paginated_collection(c.api_client.users_api.list_endpoint)

        users = tat_ca_user()
        theo_ten = {u.username: u for u in users}
        theo_email = {(getattr(u, "email", "") or "").lower(): u for u in users}
        tk = {}
        for k, n in nhom.items():
            if k in co_san:
                if co_san[k] not in theo_ten:
                    sys.exit(f"Không có tài khoản '{co_san[k]}' trên server (người {k}).")
                tk[k] = theo_ten[co_san[k]]
            elif "@" not in n["email"]:
                sys.exit(f"TEAM.md chưa có email của người {k}.")
            else:
                tk[k] = theo_email.get(n["email"])
                if tk[k] is None and n["username"] in theo_ten:
                    sys.exit(f"Username {n['username']} đã có nhưng khác email. Nếu đúng là {n['ten']} thì thêm "
                             f"--tai-khoan {k}={n['username']}")

        print("\nSẽ thực hiện:")
        for k, n in nhom.items():
            print(f"  {k}. {n['ten']}: {'dùng ' + tk[k].username if tk[k] else 'TẠO MỚI ' + n['username']}"
                  f" | task {n['task']}")
        if input("Gõ 'ok' để tiếp tục: ").strip().lower() != "ok":
            sys.exit("Đã dừng, chưa thay đổi gì.")

        for k, n in nhom.items():
            if tk[k] is None:
                mk = dang_ky(server, n["username"], n["email"])
                print(f"[tài khoản mới] {n['ten']}: {n['username']} / {mk}  (gửi riêng, đổi sau khi đăng nhập)")
        theo_ten = {u.username: u for u in tat_ca_user()}
        for k, n in nhom.items():
            tk[k] = tk[k] or theo_ten[n["username"]]

        if not any(o.slug == ORG for o in c.organizations.list()):
            c.organizations.create(models.OrganizationWriteRequest(slug=ORG, name=ORG))
        c.organization_slug = ORG
        thanh_vien = {m.user.id for m in
                      get_paginated_collection(c.api_client.memberships_api.list_endpoint, org=ORG) if m.user}
        for k, n in nhom.items():
            if tk[k].id not in thanh_vien:
                email = getattr(tk[k], "email", "") or ""
                if not email:
                    sys.exit(f"Tài khoản {tk[k].username} không có email. Thêm email trong {server}/admin rồi chạy lại.")
                c.api_client.invitations_api.create(
                    models.InvitationWriteRequest(role=models.RoleEnum("maintainer"), email=email))

        co = {t.name: t for t in c.tasks.list()}
        print()
        for k, n in nhom.items():
            t = co.get(n["task"])
            if t is None:
                print(f"Đang tạo {n['task']}...", flush=True)
                t = c.tasks.create_from_backup(BACKUP)
                t.update({"name": n["task"]})
            t.update({"assignee_id": tk[k].id})
            jobs = t.get_jobs()
            for j in jobs:
                j.update({"assignee": tk[k].id})
            print(f"{n['ten']} ({tk[k].username}) - frame {n['khuc']}: {server}/tasks/{t.id}/jobs/{jobs[0].id}")
    print(f"\nXong. Mọi người đăng nhập, bấm tên tài khoản → Organization → {ORG} rồi mở link của mình.")


if __name__ == "__main__":
    main()
