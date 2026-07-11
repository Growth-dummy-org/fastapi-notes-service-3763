from pydantic import BaseModel


class Notes(BaseModel):
    id: int
    name: str
    done: bool = False
    owner: str | None = None
