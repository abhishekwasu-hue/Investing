ROLES = {"customer": False, "seller": False, "support": True, "moderator": True, "finance": True, "admin": True, "super_admin": True}
PERMISSIONS = {
    "catalog.manage", "category.manage", "product.moderate", "product.publish", "seller.verify", "order.refund",
    "finance.view", "finance.settle", "commission.manage", "coupon.manage", "audit.view", "user.manage",
    "factory.import", "ai.manage", "support.manage", "copyright.manage", "settings.manage",
}
ROLE_PERMS = {
    "support": {"support.manage", "audit.view"},
    "moderator": {"product.moderate", "copyright.manage", "support.manage"},
    "finance": {"finance.view", "finance.settle", "order.refund", "commission.manage"},
    "admin": PERMISSIONS - {"user.manage", "settings.manage"},
    "super_admin": PERMISSIONS,
}
