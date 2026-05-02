"""
TDX 綠色運輸 — 充電樁工具模組

涵蓋：v1 EV Station/ChargingPoint/ChargingRate/Connector/ConnectorLiveStatus/Operator/ParkingRate/ServiceTime
場域：City / Air / Rail / Freeway / Ship / Tourism

共 9 個工具
"""

from typing import Optional

from pydantic import Field
from mcp.types import ToolAnnotations

from app import mcp
from tools.base_tool import api_get


_VENUE_MAP = {
    "city": "City/{vid}",
    "airport": "Air/Airport/{vid}",
    "rail": "Rail/Station/{vid}",
    "freeway": "Freeway/ServiceArea",
    "ship": "Ship/Port/{vid}",
    "tourism": "Tourism",
}


def _ev(resource, venue="city", venue_id=None, *, service="basic", **kw):
    tpl = _VENUE_MAP.get(venue, f"City/{venue}")
    segment = tpl.format(vid=venue_id) if venue_id and "{vid}" in tpl else tpl
    return api_get(f"/v1/EV/{resource}/{segment}", service=service, **kw)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_ev_station(
    venue: str = Field(default="city", description="場域: city/airport/rail/freeway/ship/tourism"),
    venue_id: Optional[str] = Field(default=None, description="場域ID"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得電動車充電站基本資料。"""
    return _ev("Station", venue, venue_id, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_ev_charging_point(
    venue: str = Field(default="city", description="場域: city/airport/rail/freeway/ship/tourism"),
    venue_id: Optional[str] = Field(default=None, description="場域ID"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得充電樁/充電點資料。"""
    return _ev("ChargingPoint", venue, venue_id, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_ev_charging_rate(
    venue: str = Field(default="city", description="場域: city/airport/rail/freeway/ship/tourism"),
    venue_id: Optional[str] = Field(default=None, description="場域ID"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得充電費率。"""
    return _ev("ChargingRate", venue, venue_id, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_ev_connector(
    venue: str = Field(default="city", description="場域: city/airport/rail/freeway/ship/tourism"),
    venue_id: Optional[str] = Field(default=None, description="場域ID"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得充電接頭規格資料。"""
    return _ev("Connector", venue, venue_id, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_ev_connector_live_status(
    venue: str = Field(default="city", description="場域: city/airport/rail/freeway/ship/tourism"),
    venue_id: Optional[str] = Field(default=None, description="場域ID"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得充電接頭即時狀態。"""
    return _ev("ConnectorLiveStatus", venue, venue_id, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_ev_operator(
    venue: str = Field(default="city", description="場域: city/airport/rail/freeway/ship/tourism"),
    venue_id: Optional[str] = Field(default=None, description="場域ID"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得充電站營運業者。"""
    return _ev("Operator", venue, venue_id, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_ev_parking_rate(
    venue: str = Field(default="city", description="場域: city/airport/rail/freeway/ship/tourism"),
    venue_id: Optional[str] = Field(default=None, description="場域ID"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得充電站停車費率。"""
    return _ev("ParkingRate", venue, venue_id, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_ev_service_time(
    venue: str = Field(default="city", description="場域: city/airport/rail/freeway/ship/tourism"),
    venue_id: Optional[str] = Field(default=None, description="場域ID"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得充電站服務時間。"""
    return _ev("ServiceTime", venue, venue_id, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_ev_authority(
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得電動車充電站業管機關。"""
    return api_get("/v1/EV/Authority", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)
