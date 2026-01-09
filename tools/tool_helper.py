from pydantic import BaseModel, Field
from langchain_core.tools import tool


class NameResult(BaseModel):
    name: str = Field(description="Выбранно имя")

@tool
def name_selector(
    country: str = Field(description="Страна"),
    sex: str = Field(description="Пол человека"),
) -> str:
    """Сгенерировать имя для человека"""
    print(f"! выбор имени для страны: [ {country} ], и пола: [ {sex} ]")
    # Здесь должна быть реальная отправка СМС через внешний шлюз
    message: str = "CLAUS"               
    return message