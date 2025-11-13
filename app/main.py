from fastapi import Body, FastAPI, HTTPException
from fastapi.params import Depends
from sqlalchemy import text
from .database import engine, get_db, Session
from .routers import item, user, auth, vote
from fastapi.middleware.cors import CORSMiddleware



# models.Base.metadata.create_all(bind=engine)


origins = ["*"]

app = FastAPI()
app.title = "My FastAPI Application"
app.version = "1.0.0"
app.description = "This is a sample FastAPI application with custom metadata."

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(item.router)
app.include_router(user.router)
app.include_router(auth.router)
app.include_router(vote.router)

@app.get("/")
async def read_root():
    return {"message": "Welcome to my FastAPI demo application!"}

@app.get("/health")
def health_check(conn: Session = Depends(get_db)):
    if conn:
        return {"status": "OK", "message": "Database connection successful."}
    else:
        raise HTTPException(status_code=500, detail="Database connection failed.")


@app.get("/db_version")
def get_database_version(conn: Session = Depends(get_db)):
    result = conn.execute(text("SELECT version()"))
        
        # .scalar() fetches the first column of the first row
    db_version = result.scalar()
    if db_version:
        return {"database_version": db_version}
    else:
        raise HTTPException(status_code=404, detail="Version not found.")


    # """
    # Fetches the current PostgreSQL server version.
    # """
    # # The connection 'conn' is now available thanks to the dependency.
    # with conn.cursor() as cur:
    #     cur.execute("SELECT version();")
    #     db_version = cur.fetchone()
    #     if db_version:
    #         return {"database_version": db_version[0]}
    #     else:
    #         raise HTTPException(status_code=404, detail="Version not found.")





