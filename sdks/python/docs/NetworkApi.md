# jgsp_client.NetworkApi

All URIs are relative to *https://online.nsmart.rs*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_network**](NetworkApi.md#get_network) | **POST** /publicapi/v1/networkextended.php | Get the full transport network (cities with stations)
[**get_network_get**](NetworkApi.md#get_network_get) | **GET** /publicapi/v1/networkextended.php | Get the transport network (GET variant, no parameters)
[**v3_api_dispatcher**](NetworkApi.md#v3_api_dispatcher) | **POST** /publicapi/v3/api.php | Unified NSmart API dispatcher (v3)


# **get_network**
> Network get_network(get_network_request)

Get the full transport network (cities with stations)

Returns every city served by the network, each with its station IDs, "pairs" (line
pair IDs per station), default station, coordinates and country.

**Novi Sad** is city `id: 72` with `454` stations (default station `7`).

⚠️ The response body is ~1.2 MB and the server can corrupt/truncate it mid-stream —
re-request on parse failure (see info section).


### Example

* Api Key Authentication (ApiKeyAuth):

```python
import jgsp_client
from jgsp_client.models.get_network_request import GetNetworkRequest
from jgsp_client.models.network import Network
from jgsp_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://online.nsmart.rs
# See configuration.py for a list of all supported configuration parameters.
configuration = jgsp_client.Configuration(
    host = "https://online.nsmart.rs"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: ApiKeyAuth
configuration.api_key['ApiKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['ApiKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with jgsp_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = jgsp_client.NetworkApi(api_client)
    get_network_request = {"action":"get_cities_extended"} # GetNetworkRequest | 

    try:
        # Get the full transport network (cities with stations)
        api_response = api_instance.get_network(get_network_request)
        print("The response of NetworkApi->get_network:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NetworkApi->get_network: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **get_network_request** | [**GetNetworkRequest**](GetNetworkRequest.md)|  | 

### Return type

[**Network**](Network.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The complete network (cities → stations → pairs) |  -  |
**403** | Missing/invalid API key or unauthenticated request |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_network_get**
> Network get_network_get()

Get the transport network (GET variant, no parameters)

Same as POST but without a request body.
**Note:** passing a query parameter (e.g. `action=...`) makes the
server return `403 Forbidden`; with no parameters it returns the
full network payload.


### Example

* Api Key Authentication (ApiKeyAuth):

```python
import jgsp_client
from jgsp_client.models.network import Network
from jgsp_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://online.nsmart.rs
# See configuration.py for a list of all supported configuration parameters.
configuration = jgsp_client.Configuration(
    host = "https://online.nsmart.rs"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: ApiKeyAuth
configuration.api_key['ApiKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['ApiKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with jgsp_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = jgsp_client.NetworkApi(api_client)

    try:
        # Get the transport network (GET variant, no parameters)
        api_response = api_instance.get_network_get()
        print("The response of NetworkApi->get_network_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NetworkApi->get_network_get: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**Network**](Network.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The complete network payload |  -  |
**403** | Missing/invalid API key or unauthenticated request |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v3_api_dispatcher**
> V3ApiDispatcher200Response v3_api_dispatcher(action, session_id=session_id, ibfm=ibfm, base=base, station_id=station_id, station_uid=station_uid, line_number=line_number, line_number_for_display=line_number_for_display, var_date=var_date, time=time, direction_id_for_display=direction_id_for_display, start_station_id=start_station_id, station_from=station_from, station_to=station_to, version=version)

Unified NSmart API dispatcher (v3)

Single endpoint used by the NSmart app (6.59+). All API calls are
routed here as **POST** requests with an
`application/x-www-form-urlencoded` body (the APK's Retrofit
interfaces are form-encoded POSTs: `Content-Type:
application/x-www-form-urlencoded` plus the static
`X-Api-Authentication` key). Some manual call sites in the APK
additionally repeat the same parameters in the URL query string.
Recovered by decompiling the NSmart APK; not yet usable from
outside because unauthenticated requests are rejected with
`401 Unauthorized`.
Known action verbs include: get_cities_extended,
get_cities_extended_zip, get_timetable, get_timetable_for_stations,
get_user_info, get_user_live_address, get_favourite_stations,
get_user_credit_cards, get_news, get_surveys, get_votings,
get_articles_for_sale, get_allsecure_info, get_relation_stations,
get_passenger_line_json_data, get_gtfs_alerts,
validate_transaction, finalize_transaction, and realtime actions
(data_bulletin, line_route, route_insight) which send an
encrypted `base` parameter.
Some operations require an `X-API-INTEGRITY` header (App Check /
Play Integrity token) in addition to the static
`X-Api-Authentication` key, and some require a valid `session_id`.


### Example

* Api Key Authentication (ApiKeyAuth):

```python
import jgsp_client
from jgsp_client.models.v3_api_dispatcher200_response import V3ApiDispatcher200Response
from jgsp_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://online.nsmart.rs
# See configuration.py for a list of all supported configuration parameters.
configuration = jgsp_client.Configuration(
    host = "https://online.nsmart.rs"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: ApiKeyAuth
configuration.api_key['ApiKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['ApiKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with jgsp_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = jgsp_client.NetworkApi(api_client)
    action = 'action_example' # str | Action verb selecting the operation.
    session_id = 'session_id_example' # str | Session identifier obtained after login (required for user-scoped actions). (optional)
    ibfm = 'ibfm_example' # str | Operator/company code (e.g. `TM000001`). (optional)
    base = 'base_example' # str | Encrypted payload used by realtime actions (data_bulletin, line_route). (optional)
    station_id = 56 # int |  (optional)
    station_uid = 56 # int |  (optional)
    line_number = 'line_number_example' # str |  (optional)
    line_number_for_display = 'line_number_for_display_example' # str |  (optional)
    var_date = 'var_date_example' # str |  (optional)
    time = 'time_example' # str |  (optional)
    direction_id_for_display = 'direction_id_for_display_example' # str |  (optional)
    start_station_id = 56 # int |  (optional)
    station_from = 56 # int |  (optional)
    station_to = 56 # int |  (optional)
    version = 'version_example' # str |  (optional)

    try:
        # Unified NSmart API dispatcher (v3)
        api_response = api_instance.v3_api_dispatcher(action, session_id=session_id, ibfm=ibfm, base=base, station_id=station_id, station_uid=station_uid, line_number=line_number, line_number_for_display=line_number_for_display, var_date=var_date, time=time, direction_id_for_display=direction_id_for_display, start_station_id=start_station_id, station_from=station_from, station_to=station_to, version=version)
        print("The response of NetworkApi->v3_api_dispatcher:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling NetworkApi->v3_api_dispatcher: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **action** | **str**| Action verb selecting the operation. | 
 **session_id** | **str**| Session identifier obtained after login (required for user-scoped actions). | [optional] 
 **ibfm** | **str**| Operator/company code (e.g. &#x60;TM000001&#x60;). | [optional] 
 **base** | **str**| Encrypted payload used by realtime actions (data_bulletin, line_route). | [optional] 
 **station_id** | **int**|  | [optional] 
 **station_uid** | **int**|  | [optional] 
 **line_number** | **str**|  | [optional] 
 **line_number_for_display** | **str**|  | [optional] 
 **var_date** | **str**|  | [optional] 
 **time** | **str**|  | [optional] 
 **direction_id_for_display** | **str**|  | [optional] 
 **start_station_id** | **int**|  | [optional] 
 **station_from** | **int**|  | [optional] 
 **station_to** | **int**|  | [optional] 
 **version** | **str**|  | [optional] 

### Return type

[**V3ApiDispatcher200Response**](V3ApiDispatcher200Response.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: application/x-www-form-urlencoded
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**401** | Unauthorized — X-API-Integrity token and/or valid session required. |  -  |
**200** | Action-dependent payload. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

