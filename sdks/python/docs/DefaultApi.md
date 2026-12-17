# jgsp_client.DefaultApi

All URIs are relative to *https://online.nsmart.rs*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_station_announcements_deprecated**](DefaultApi.md#get_station_announcements_deprecated) | **GET** /publicapi/v1/announcement/announcement.php | Deprecated — returns 403 Forbidden


# **get_station_announcements_deprecated**
> get_station_announcements_deprecated()

Deprecated — returns 403 Forbidden

The server blocks this path (HTTP 403) as of the 2026-12 API change.
Live arrivals are no longer served via this endpoint; the NSmart app
uses the unified v3 endpoint (`/publicapi/v3/api.php`).


### Example

* Api Key Authentication (ApiKeyAuth):

```python
import jgsp_client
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
    api_instance = jgsp_client.DefaultApi(api_client)

    try:
        # Deprecated — returns 403 Forbidden
        api_instance.get_station_announcements_deprecated()
    except Exception as e:
        print("Exception when calling DefaultApi->get_station_announcements_deprecated: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

void (empty response body)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**403** | Missing/invalid API key or unauthenticated request |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

