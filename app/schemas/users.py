from pydantic import Field, BaseModel

class SchemaUserLogin(BaseModel):
    login: str = Field(
        min_length=4,
        max_length=30
    )
    password: str = Field(
        min_length=8,
        max_length=255
    )