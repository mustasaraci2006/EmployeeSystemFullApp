from pydantic import BaseModel, Field

class DepartmentCreateRequest(BaseModel):
    # ... => required
    name: str = Field(..., min_length=3, max_length=255)
    # None => optional
    description: str | None= Field(default=None, max_length=255)


