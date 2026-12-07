"""Account routes for DesignSpace."""

from fastapi import APIRouter, Request, Response, Form, HTTPException
from fastapi.responses import RedirectResponse
from pydantic import ValidationError
from app import security
from app.schemas import SignupInput, LoginInput, PublicUser

router = APIRouter()


@router.get("/api/csrf")
def api_csrf(request: Request, response: Response):
    """Provide a CSRF token for same-origin requests."""
    return {"csrf_token": security.csrf_token(request, response)}


@router.post("/api/signup", status_code=201, response_model=PublicUser)
def api_signup(request: Request, credentials: SignupInput):
    """Register a new member account."""
    security.require_csrf(request, request.headers.get("X-CSRF-Token"))
    security.limit_signup(request)
    return security.signup(
        request.app.state.settings,
        credentials.username,
        credentials.password,
    )


@router.post("/api/login", response_model=PublicUser)
def api_login(request: Request, response: Response, credentials: LoginInput):
    """Authenticate an existing member."""
    security.require_csrf(request, request.headers.get("X-CSRF-Token"))
    return security.login(
        request,
        response,
        credentials.username,
        credentials.password,
    )


@router.get("/api/me", response_model=PublicUser)
def api_me(request: Request):
    """Return the authenticated user's public identity."""
    return security.require_user(request)


@router.post("/api/logout")
def api_logout(request: Request, response: Response):
    """Revoke the current session."""
    security.require_csrf(request, request.headers.get("X-CSRF-Token"))
    security.logout(request, response)
    return {"status": "ok"}


def account_page(request, name, username="", error="", status=200):
    """Render an account form with a protected CSRF token."""
    response = request.app.state.templates.TemplateResponse(
        request=request,
        name=name,
        context={"username": username, "error": error, "csrf_token": ""},
        status_code=status,
    )
    token = security.csrf_token(request, response)
    page = request.app.state.templates.TemplateResponse(
        request=request,
        name=name,
        context={"username": username, "error": error, "csrf_token": token},
        status_code=status,
    )
    for key, value in response.raw_headers:
        if key == b"set-cookie":
            page.raw_headers.append((key, value))
    return page


@router.get("/signup", include_in_schema=False)
def signup_page(request: Request):
    """Display the signup form."""
    return account_page(request, "signup.html")


@router.post("/signup", include_in_schema=False)
def signup_form(
    request: Request,
    username: str = Form(""),
    password: str = Form(""),
    csrf_token: str = Form(""),
):
    """Register a member through the browser."""
    try:
        security.require_csrf(request, csrf_token)
        security.limit_signup(request)
        security.signup(request.app.state.settings, username, password)
    except ValidationError:
        return account_page(
            request,
            "signup.html",
            username.strip().lower(),
            "Check your username and password.",
            422,
        )
    except HTTPException as error:
        return account_page(
            request,
            "signup.html",
            username.strip().lower(),
            error.detail,
            error.status_code,
        )
    return RedirectResponse("/login", status_code=303)


@router.get("/login", include_in_schema=False)
def login_page(request: Request):
    """Display the login form."""
    return account_page(request, "login.html")


@router.post("/login", include_in_schema=False)
def login_form(
    request: Request,
    username: str = Form(""),
    password: str = Form(""),
    csrf_token: str = Form(""),
):
    """Authenticate a member through the browser."""
    response = RedirectResponse("/dashboard", status_code=303)
    try:
        security.require_csrf(request, csrf_token)
        credentials = LoginInput(username=username, password=password)
        security.login(request, response, credentials.username, credentials.password)
    except ValidationError:
        return account_page(
            request,
            "login.html",
            username.strip().lower(),
            "Check your credentials.",
            422,
        )
    except HTTPException as error:
        return account_page(
            request,
            "login.html",
            username.strip().lower(),
            error.detail,
            error.status_code,
        )
    return response


@router.get("/dashboard", include_in_schema=False)
def dashboard(request: Request):
    """Protect the personal dashboard."""
    user = security.authenticate(request)
    if not user:
        return RedirectResponse("/login", status_code=303)
    return account_page(request, "dashboard.html", user["username"])


@router.post("/logout", include_in_schema=False)
def logout_form(request: Request, csrf_token: str = Form("")):
    """Revoke the session and return to login."""
    security.require_csrf(request, csrf_token)
    response = RedirectResponse("/login", status_code=303)
    security.logout(request, response)
    return response
