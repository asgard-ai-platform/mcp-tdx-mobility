"""
TDX 公共運輸 — 自行車工具模組

涵蓋：v2 Bike 即時/車站 + Cycling 自行車道線型

共 4 個工具
"""

from typing import Optional

from pydantic import Field
from mcp.types import ToolAnnotations

from app import mcp
from tools.base_tool import api_get


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_bike_availability(
    city: Optional[str] = Field(default=None, description="縣市代碼 (e.g. Taipei)"),
    near_by: Optional[str] = Field(default=None, description="附近查詢 lat,lon,dist_m"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得公共自行車即時車位資料。支援附近查詢。"""
    if near_by:
        parts = [p.strip() for p in near_by.split(",")]
        params = {"$spatialFilter": f"nearby({parts[0]},{parts[1]},{parts[2] if len(parts)>2 else '500'})"}
        return api_get("/v2/Bike/Availability/NearBy", service="advanced", params=params,
                       top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)
    return api_get(f"/v2/Bike/Availability/City/{city}", service=service,
                   top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_bike_station(
    city: Optional[str] = Field(default=None, description="縣市代碼"),
    near_by: Optional[str] = Field(default=None, description="附近查詢 lat,lon,dist_m"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得公共自行車站點資料。支援附近查詢。"""
    if near_by:
        parts = [p.strip() for p in near_by.split(",")]
        params = {"$spatialFilter": f"nearby({parts[0]},{parts[1]},{parts[2] if len(parts)>2 else '500'})"}
        return api_get("/v2/Bike/Station/NearBy", service="advanced", params=params,
                       top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)
    return api_get(f"/v2/Bike/Station/City/{city}", service=service,
                   top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_cycling_shape(
    city: str = Field(description="縣市代碼"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得自行車道線型 GIS 資料。"""
    return api_get(f"/v2/Cycling/Shape/City/{city}", service=service,
                   top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_bike_historical(
    city: str = Field(description="縣市代碼"),
    resource: str = Field(default="Availability", description="Availability 或 Station"),
    date: Optional[str] = Field(default=None, description="指定日期 YYYY-MM-DD"),
    s_date: Optional[str] = Field(default=None, description="版本起日 YYYY-MM-DD（Station 用）"),
    e_date: Optional[str] = Field(default=None, description="版本迄日 YYYY-MM-DD（Station 用）"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="historical", description="服務層級"),
) -> dict:
    """取得自行車歷史資料。Availability 需 date；Station 支援 date 或 s_date+e_date。"""
    if resource == "Availability":
        path = f"/v2/Historical/Bike/Availability/{city}"
    elif s_date and e_date:
        path = f"/v2/Historical/Bike/Station/DataVersion/SDate/{s_date}/EDate/{e_date}/City/{city}"
    elif date:
        path = f"/v2/Historical/Bike/Station/Date/{date}/City/{city}"
    else:
        return {"error": "date or s_date+e_date required for Station", "code": 400}
    return api_get(path, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)
