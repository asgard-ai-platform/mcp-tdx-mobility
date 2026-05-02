"""
TDX 停車資訊工具模組

涵蓋：v1 OffStreet（路外）/ OnStreet（路邊）停車場
場域：City / Air / Rail / Road / Ship / Tourism / NearBy
資源：CarPark, Operator, ParkingAvailability, ParkingRate, ParkingSpace, ParkingEntranceExit,
      ParkingFacility, ParkingServiceTime, ParkingTicketing, ParkingSpot, ParkingSpotAvailability,
      ParkingSegment, ParkingSegmentAvailability, ParkingSegmentRate, ParkingSegmentSpace,
      ParkingSegmentChargeTime, Authority, Alert, News, Historical

共 20 個工具
"""

from typing import Optional

from pydantic import Field
from mcp.types import ToolAnnotations

from app import mcp
from tools.base_tool import api_get


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

_VENUE_MAP = {
    "city": "City/{venue_id}",
    "airport": "Air/Airport/{venue_id}",
    "rail": "Rail/Station/{venue_id}",
    "freeway": "Road/Freeway/ServiceArea",
    "ship": "Ship/Port/{venue_id}",
    "tourism": "Tourism",
}


def _parking_path(street: str, resource: str, venue: str, venue_id: str | None = None):
    tpl = _VENUE_MAP.get(venue, f"City/{venue}")
    segment = tpl.format(venue_id=venue_id) if venue_id and "{venue_id}" in tpl else tpl
    return f"/v1/Parking/{street}/{resource}/{segment}"


def _off(resource, venue="city", venue_id=None, *, service="basic", **kw):
    path = _parking_path("OffStreet", resource, venue, venue_id)
    return api_get(path, service=service, **kw)


def _on(resource, city=None, *, service="basic", **kw):
    path = f"/v1/Parking/OnStreet/{resource}/City/{city}" if city else f"/v1/Parking/OnStreet/{resource}"
    return api_get(path, service=service, **kw)


def _odata(**kw):
    return {k: v for k, v in kw.items() if v is not None}


# ===========================================================================
# OffStreet 路外停車場
# ===========================================================================

@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_parking_car_park(
    venue: str = Field(default="city", description="場域: city/airport/rail/freeway/ship/tourism"),
    venue_id: Optional[str] = Field(default=None, description="場域ID: 縣市代碼(city)/機場管理機關(airport)/軌道業者(rail)/港口管理機關(ship)"),
    near_by: Optional[str] = Field(default=None, description="附近查詢 lat,lon,dist_m"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得路外停車場基本資料。支援依場域和附近查詢。"""
    if near_by:
        parts = [p.strip() for p in near_by.split(",")]
        params = {"$spatialFilter": f"nearby({parts[0]},{parts[1]},{parts[2] if len(parts)>2 else '500'})"}
        return api_get("/v1/Parking/OffStreet/CarPark/NearBy", service="advanced", params=params,
                       top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)
    return _off("CarPark", venue, venue_id, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_parking_car_park_to(
    venue: str = Field(default="airport", description="關聯場域: airport/rail/freeway/tourism"),
    venue_id: Optional[str] = Field(default=None, description="場域ID"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得場站周邊停車場（關聯停車場）。"""
    mapping = {
        "airport": f"Air/Airport/{venue_id}" if venue_id else "Air/Airport",
        "rail": f"Rail/Station/{venue_id}" if venue_id else "Rail/Station",
        "freeway": "Road/Freeway/ServiceArea",
        "tourism": "Toursim/ScenicSpot",
    }
    segment = mapping.get(venue, f"Air/Airport/{venue_id}")
    path = f"/v1/Parking/OffStreet/CarPark/To/{segment}"
    return api_get(path, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_parking_availability(
    venue: str = Field(default="city", description="場域: city/airport/rail/freeway/tourism"),
    venue_id: Optional[str] = Field(default=None, description="場域ID"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得路外停車場即時剩餘車位。"""
    return _off("ParkingAvailability", venue, venue_id, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_parking_rate(
    venue: str = Field(default="city", description="場域: city/airport/rail/freeway/ship/tourism"),
    venue_id: Optional[str] = Field(default=None, description="場域ID"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得路外停車場費率。"""
    return _off("ParkingRate", venue, venue_id, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_parking_space(
    venue: str = Field(default="city", description="場域: city/airport/rail/freeway/ship/tourism"),
    venue_id: Optional[str] = Field(default=None, description="場域ID"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得路外停車場車位資訊。"""
    return _off("ParkingSpace", venue, venue_id, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_parking_entrance_exit(
    venue: str = Field(default="city", description="場域: city/airport/rail/freeway/ship/tourism"),
    venue_id: Optional[str] = Field(default=None, description="場域ID"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得路外停車場出入口資料。"""
    return _off("ParkingEntranceExit", venue, venue_id, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_parking_facility(
    venue: str = Field(default="city", description="場域: city/airport/rail/freeway/ship/tourism"),
    venue_id: Optional[str] = Field(default=None, description="場域ID"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得路外停車場設施資料。"""
    return _off("ParkingFacility", venue, venue_id, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_parking_service_time(
    venue: str = Field(default="city", description="場域: city/airport/rail/freeway/ship/tourism"),
    venue_id: Optional[str] = Field(default=None, description="場域ID"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得路外停車場服務時間。"""
    return _off("ParkingServiceTime", venue, venue_id, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_parking_ticketing(
    venue: str = Field(default="city", description="場域: city/airport/rail/freeway/ship/tourism"),
    venue_id: Optional[str] = Field(default=None, description="場域ID"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得路外停車場票證。"""
    return _off("ParkingTicketing", venue, venue_id, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_parking_operator(
    venue: str = Field(default="city", description="場域: city/airport/rail/freeway/ship/tourism"),
    venue_id: Optional[str] = Field(default=None, description="場域ID"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得路外停車場業者資料。"""
    return _off("Operator", venue, venue_id, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_parking_authority(
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得停車業管機關。"""
    return api_get("/v1/Parking/Authority", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_parking_alert(
    venue: str = Field(default="city", description="場域: city/airport/rail"),
    venue_id: Optional[str] = Field(default=None, description="場域ID"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得停車場通阻資訊。"""
    mapping = {"city": f"City/{venue_id}", "airport": f"Air/Airport/{venue_id}", "rail": f"Rail/Station/{venue_id}"}
    segment = mapping.get(venue, f"City/{venue_id}")
    return api_get(f"/v1/Parking/Alert/{segment}", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_parking_news(
    venue: str = Field(default="airport", description="場域: airport/rail"),
    venue_id: str = Field(description="場域ID（管理機關或業者代碼）"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得停車場最新消息。"""
    mapping = {"airport": f"Air/Airport/{venue_id}", "rail": f"Rail/Station/{venue_id}"}
    segment = mapping.get(venue, f"Air/Airport/{venue_id}")
    return api_get(f"/v1/Parking/News/{segment}", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


# ===========================================================================
# OffStreet Spot 路外車格
# ===========================================================================

@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_parking_offstreet_spot(
    city: str = Field(description="縣市代碼"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得路外停車格資料。"""
    return api_get(f"/v1/Parking/OffStreet/ParkingSpot/City/{city}", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_parking_offstreet_spot_availability(
    city: str = Field(description="縣市代碼"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得路外停車格即時狀態。"""
    return api_get(f"/v1/Parking/OffStreet/ParkingSpotAvailability/City/{city}", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


# ===========================================================================
# OnStreet 路邊停車
# ===========================================================================

@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_parking_onstreet_segment(
    city: str = Field(description="縣市代碼"),
    resource: str = Field(default="ParkingSegment", description="路邊資源: ParkingSegment/ParkingSegmentAvailability/ParkingSegmentRate/ParkingSegmentSpace/ParkingSegmentChargeTime"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得路邊停車路段資料。resource: ParkingSegment(路段)/ParkingSegmentAvailability(即時)/ParkingSegmentRate(費率)/ParkingSegmentSpace(車位)/ParkingSegmentChargeTime(收費時段)。"""
    return _on(resource, city, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_parking_onstreet_spot(
    city: str = Field(description="縣市代碼"),
    near_by: Optional[str] = Field(default=None, description="附近查詢 lat,lon,dist_m"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得路邊停車格資料。支援附近查詢。"""
    if near_by:
        parts = [p.strip() for p in near_by.split(",")]
        params = {"$spatialFilter": f"nearby({parts[0]},{parts[1]},{parts[2] if len(parts)>2 else '500'})"}
        return api_get("/v1/Parking/OnStreet/ParkingSpot/NearBy", service="advanced", params=params,
                       top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)
    return _on("ParkingSpot", city, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_parking_onstreet_spot_availability(
    city: str = Field(description="縣市代碼"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得路邊停車格即時狀態。"""
    return _on("ParkingSpotAvailability", city, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_parking_onstreet_spot_charge_time(
    city: str = Field(description="縣市代碼"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得路邊停車格收費時段。"""
    return _on("ParkingSpotChargeTime", city, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)
