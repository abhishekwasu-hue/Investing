from ..config import settings


def get_provider(name: str | None = None):
    name = name or settings.payment_provider
    if name == "sandbox":
        if settings.is_prod:
            raise RuntimeError("Sandbox provider is not allowed in production")
        from .sandbox import SandboxProvider
        return SandboxProvider()
    if name == "razorpay":
        from .razorpay import RazorpayProvider
        return RazorpayProvider()
    raise RuntimeError(f"unknown payment provider {name}")
