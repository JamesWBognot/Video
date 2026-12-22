import logging

from fastapi import Depends, FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from . import logs
from .api import auth, billing, channels, library, projects, settings
from .api.deps import same_origin
from .config import get_settings
from .pipeline.shooting_script import ScriptError
from .services.credits import LimitReached
from .services.projects import NotReady

logs.setup()
log = logging.getLogger("reelforge.api")
_prod = get_settings().env == "production"
app = FastAPI(title="Reelforge API", version="0.1.0", dependencies=[Depends(same_origin)], docs_url=None if _prod else "/api/docs", redoc_url=None,
              openapi_url=None if _prod else "/api/openapi.json")
for r in (auth, projects, library, channels, settings, billing):
    app.include_router(r.router)


@app.exception_handler(NotReady)
@app.exception_handler(ScriptError)
def _not_ready(_: Request, e: Exception):
    return JSONResponse({"detail": str(e)}, 409 if isinstance(e, NotReady) else 422)


@app.exception_handler(LimitReached)
def _limit(_: Request, e: LimitReached):
    return JSONResponse({"detail": str(e), "code": "limit"}, 402)


@app.exception_handler(RequestValidationError)
def _invalid(_: Request, e: RequestValidationError):
    first = e.errors()[0]
    field = ".".join(str(x) for x in first["loc"] if x not in ("body", "query"))
    return JSONResponse({"detail": f"{field}: {first['msg']}" if field else first["msg"]}, 422)


@app.exception_handler(Exception)
def _crash(request: Request, e: Exception):
    log.error("%s %s failed", request.method, request.url.path, exc_info=e)
    return JSONResponse({"detail": "Something went wrong on our side. It has been logged."}, 500)
