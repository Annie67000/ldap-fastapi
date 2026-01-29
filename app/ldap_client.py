# from ldap3 import Server, Connection, ALL, SUBTREE
# from app.config import LDAP_URI, LDAP_BIND_DN, LDAP_PASSWORD, LDAP_BASE_DN
# from app.config import (
#     LDAP_URI,
#     LDAP_BIND_DN,
#     LDAP_PASSWORD,
#     LDAP_BASE_DN
# )

# ATTRIBUTES = ["cn", "mail", "departmentNumber", "ou"]

# def get_people():
#     conn = ldap.initialize(LDAP_URI)
#     conn.set_option(ldap.OPT_PROTOCOL_VERSION, 3)
#     conn.set_option(ldap.OPT_REFERRALS, 0)

#     conn.simple_bind_s(LDAP_BIND_DN, LDAP_PASSWORD)

#     results = conn.search_s(
#         LDAP_BASE_DN,
#         ldap.SCOPE_SUBTREE,
#         "(objectClass=person)",
#         ATTRIBUTES
#     )

#     people = []

#     for dn, entry in results:
#         if not dn:
#             continue

#         people.append({
#             "cn": entry.get("cn", [b""])[0].decode(),
#             "mail": entry.get("mail", [b""])[0].decode(),
#             "department": (
#                 entry.get("departmentNumber", entry.get("ou", [b"Unknown"]))
#             )[0].decode()
#         })

#     conn.unbind_s()
#     return people

from ldap3 import Server, Connection, ALL, SUBTREE
from app.config import (
    LDAP_URI,
    LDAP_BIND_DN,
    LDAP_PASSWORD,
    LDAP_BASE_DN
)

ATTRIBUTES = ["cn", "mail", "departmentNumber", "ou"]

def get_people():
    server = Server(LDAP_URI, get_info=ALL)

    conn = Connection(
        server,
        user=LDAP_BIND_DN,
        password=LDAP_PASSWORD,
        auto_bind=True
    )

    conn.search(
        search_base=LDAP_BASE_DN,
        search_filter="(objectClass=person)",
        search_scope=SUBTREE,
        attributes=ATTRIBUTES
    )

    people = []

    for entry in conn.entries:
        people.append({
            "cn": entry.cn.value if entry.cn else "",
            "mail": entry.mail.value if entry.mail else "",
            "department": (
                entry.departmentNumber.value
                if entry.departmentNumber
                else (entry.ou.value if entry.ou else "Unknown")
            )
        })

    conn.unbind()
    return people
