from .nik import ROUTE as r_nik
from .photo_nik import ROUTE as r_photo_nik
from .bpjs import ROUTE as r_bpjs
from .kk import ROUTE as r_kk
from .lokasi import ROUTE as r_lokasi
from .tnkb import ROUTE as r_tnkb
from .nama import ROUTE as r_nama
from .imei import ROUTE as r_imei
from .ewallet import ROUTE as r_ewallet

# 10 modul tambahan (aman/membangun utilitas)
from .health import ROUTE as r_health
from .info import ROUTE as r_info
from .time_ep import ROUTE as r_time
from .echo import ROUTE as r_echo
from .uuidgen import ROUTE as r_uuidgen
from .lorem import ROUTE as r_lorem
from .currency import ROUTE as r_currency
from .weather import ROUTE as r_weather
from .postal import ROUTE as r_postal
from .provider import ROUTE as r_provider

ROUTES = {
    r_nik["path"]: r_nik,
    r_photo_nik["path"]: r_photo_nik,
    r_bpjs["path"]: r_bpjs,
    r_kk["path"]: r_kk,
    r_lokasi["path"]: r_lokasi,
    r_tnkb["path"]: r_tnkb,
    r_nama["path"]: r_nama,
    r_imei["path"]: r_imei,
    r_ewallet["path"]: r_ewallet,
    r_health["path"]: r_health,
    r_info["path"]: r_info,
    r_time["path"]: r_time,
    r_echo["path"]: r_echo,
    r_uuidgen["path"]: r_uuidgen,
    r_lorem["path"]: r_lorem,
    r_currency["path"]: r_currency,
    r_weather["path"]: r_weather,
    r_postal["path"]: r_postal,
    r_provider["path"]: r_provider,
}
