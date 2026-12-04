from pydantic import BaseModel, field_validator

class ID(BaseModel):
    name: str

    def __str__(self) -> str:
        return self.name


class KIND(BaseModel):
    name: str

    def __str__(self) -> str:
        return self.name


class ENDPOINT(BaseModel):
    name: str

    @field_validator("name")
    @classmethod
    def check_opcua_url(cls, v: str) -> str:
        if not v.startswith(("opc.tcp://", "tcp://", "udp://")):
            raise ValueError("endpoint must be an OPC UA URL")
        return v

    def __str__(self) -> str:
        return self.name