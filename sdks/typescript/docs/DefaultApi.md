# DefaultApi

All URIs are relative to *https://online.nsmart.rs*

| Method | HTTP request | Description |
|------------- | ------------- | -------------|
| [**getStationAnnouncementsDeprecated**](DefaultApi.md#getstationannouncementsdeprecated) | **GET** /publicapi/v1/announcement/announcement.php | Deprecated — returns 403 Forbidden |



## getStationAnnouncementsDeprecated

> getStationAnnouncementsDeprecated()

Deprecated — returns 403 Forbidden

The server blocks this path (HTTP 403) as of the 2026-12 API change. Live arrivals are no longer served via this endpoint; the NSmart app uses the unified v3 endpoint (&#x60;/publicapi/v3/api.php&#x60;). 

### Example

```ts
import {
  Configuration,
  DefaultApi,
} from '';
import type { GetStationAnnouncementsDeprecatedRequest } from '';

async function example() {
  console.log("🚀 Testing  SDK...");
  const config = new Configuration({ 
    // To configure API key authorization: ApiKeyAuth
    apiKey: "YOUR API KEY",
  });
  const api = new DefaultApi(config);

  try {
    const data = await api.getStationAnnouncementsDeprecated();
    console.log(data);
  } catch (error) {
    console.error(error);
  }
}

// Run the test
example().catch(console.error);
```

### Parameters

This endpoint does not need any parameter.

### Return type

`void` (Empty response body)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **403** | Missing/invalid API key or unauthenticated request |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)

