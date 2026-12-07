"""APP-003: Enforce member/admin permissions on the server."""

from fastapi import APIRouter, Request
from fastapi.responses import RedirectResponse

from app import security

router = APIRouter()


@router.get("/api/admin")
def api_admin(request: Request):
    """Allow only users whose current database role is admin."""
    admin = security.require_admin(request)
    return {
        "status": "ok",
        "message": "Admin access granted.",
        "username": admin["username"],
        "role": admin["role"],
    }


@router.get("/admin", include_in_schema=False)
def admin_page(request: Request):
    """Protect the admin page and display a friendly denial page."""
    user = security.authenticate(request)

    if not user:
        return RedirectResponse("/login", status_code=303)

    if user["role"] != "admin":
        return request.app.state.templates.TemplateResponse(
            request=request,
            name="admin-denied.html",
            context={},
            status_code=403,
        )

    return request.app.state.templates.TemplateResponse(
        request=request,
        name="admin.html",
        context={"admin": user},
    )
