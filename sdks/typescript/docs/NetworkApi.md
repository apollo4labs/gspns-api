# NetworkApi

All URIs are relative to *https://online.nsmart.rs*

| Method | HTTP request | Description |
|------------- | ------------- | -------------|
| [**getNetwork**](NetworkApi.md#getnetworkoperation) | **POST** /publicapi/v1/networkextended.php | Get the full transport network (cities with stations) |
| [**getNetworkGet**](NetworkApi.md#getnetworkget) | **GET** /publicapi/v1/networkextended.php | Get the transport network (GET variant, no parameters) |
| [**v3ApiDispatcher**](NetworkApi.md#v3apidispatcher) | **POST** /publicapi/v3/api.php | Unified NSmart API dispatcher (v3) |



## getNetwork

> Network getNetwork(getNetworkRequest)

Get the full transport network (cities with stations)

Returns every city served by the network, each with its station IDs, \&quot;pairs\&quot; (line pair IDs per station), default station, coordinates and country.  **Novi Sad** is city &#x60;id: 72&#x60; with &#x60;454&#x60; stations (default station &#x60;7&#x60;).  ⚠️ The response body is ~1.2 MB and the server can corrupt/truncate it mid-stream — re-request on parse failure (see info section). 

### Example

```ts
import {
  Configuration,
  NetworkApi,
} from '';
import type { GetNetworkOperationRequest } from '';

async function example() {
  console.log("🚀 Testing  SDK...");
  const config = new Configuration({ 
    // To configure API key authorization: ApiKeyAuth
    apiKey: "YOUR API KEY",
  });
  const api = new NetworkApi(config);

  const body = {
    // GetNetworkRequest
    getNetworkRequest: {"action":"get_cities_extended"},
  } satisfies GetNetworkOperationRequest;

  try {
    const data = await api.getNetwork(body);
    console.log(data);
  } catch (error) {
    console.error(error);
  }
}

// Run the test
example().catch(console.error);
```

### Parameters


| Name | Type | Description  | Notes |
|------------- | ------------- | ------------- | -------------|
| **getNetworkRequest** | [GetNetworkRequest](GetNetworkRequest.md) |  | |

### Return type

[**Network**](Network.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

- **Content-Type**: `application/json`
- **Accept**: `application/json`


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | The complete network (cities → stations → pairs) |  -  |
| **403** | Missing/invalid API key or unauthenticated request |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


## getNetworkGet

> Network getNetworkGet()

Get the transport network (GET variant, no parameters)

Same as POST but without a request body. **Note:** passing a query parameter (e.g. &#x60;action&#x3D;...&#x60;) makes the server return &#x60;403 Forbidden&#x60;; with no parameters it returns the full network payload. 

### Example

```ts
import {
  Configuration,
  NetworkApi,
} from '';
import type { GetNetworkGetRequest } from '';

async function example() {
  console.log("🚀 Testing  SDK...");
  const config = new Configuration({ 
    // To configure API key authorization: ApiKeyAuth
    apiKey: "YOUR API KEY",
  });
  const api = new NetworkApi(config);

  try {
    const data = await api.getNetworkGet();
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

[**Network**](Network.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | The complete network payload |  -  |
| **403** | Missing/invalid API key or unauthenticated request |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


## v3ApiDispatcher

> V3ApiDispatcher200Response v3ApiDispatcher(action, sessionId, ibfm, base, stationId, stationUid, lineNumber, lineNumberForDisplay, date, time, directionIdForDisplay, startStationId, stationFrom, stationTo, version)

Unified NSmart API dispatcher (v3)

Single endpoint used by the NSmart app (6.59+). All API calls are routed here as **POST** requests with an &#x60;application/x-www-form-urlencoded&#x60; body (the APK\&#39;s Retrofit interfaces are form-encoded POSTs: &#x60;Content-Type: application/x-www-form-urlencoded&#x60; plus the static &#x60;X-Api-Authentication&#x60; key). Some manual call sites in the APK additionally repeat the same parameters in the URL query string. Recovered by decompiling the NSmart APK; not yet usable from outside because unauthenticated requests are rejected with &#x60;401 Unauthorized&#x60;. Known action verbs include: get_cities_extended, get_cities_extended_zip, get_timetable, get_timetable_for_stations, get_user_info, get_user_live_address, get_favourite_stations, get_user_credit_cards, get_news, get_surveys, get_votings, get_articles_for_sale, get_allsecure_info, get_relation_stations, get_passenger_line_json_data, get_gtfs_alerts, validate_transaction, finalize_transaction, and realtime actions (data_bulletin, line_route, route_insight) which send an encrypted &#x60;base&#x60; parameter. Some operations require an &#x60;X-API-INTEGRITY&#x60; header (App Check / Play Integrity token) in addition to the static &#x60;X-Api-Authentication&#x60; key, and some require a valid &#x60;session_id&#x60;. 

### Example

```ts
import {
  Configuration,
  NetworkApi,
} from '';
import type { V3ApiDispatcherRequest } from '';

async function example() {
  console.log("🚀 Testing  SDK...");
  const config = new Configuration({ 
    // To configure API key authorization: ApiKeyAuth
    apiKey: "YOUR API KEY",
  });
  const api = new NetworkApi(config);

  const body = {
    // string | Action verb selecting the operation.
    action: action_example,
    // string | Session identifier obtained after login (required for user-scoped actions). (optional)
    sessionId: sessionId_example,
    // string | Operator/company code (e.g. `TM000001`). (optional)
    ibfm: ibfm_example,
    // string | Encrypted payload used by realtime actions (data_bulletin, line_route). (optional)
    base: base_example,
    // number (optional)
    stationId: 56,
    // number (optional)
    stationUid: 56,
    // string (optional)
    lineNumber: lineNumber_example,
    // string (optional)
    lineNumberForDisplay: lineNumberForDisplay_example,
    // string (optional)
    date: date_example,
    // string (optional)
    time: time_example,
    // string (optional)
    directionIdForDisplay: directionIdForDisplay_example,
    // number (optional)
    startStationId: 56,
    // number (optional)
    stationFrom: 56,
    // number (optional)
    stationTo: 56,
    // string (optional)
    version: version_example,
  } satisfies V3ApiDispatcherRequest;

  try {
    const data = await api.v3ApiDispatcher(body);
    console.log(data);
  } catch (error) {
    console.error(error);
  }
}

// Run the test
example().catch(console.error);
```

### Parameters


| Name | Type | Description  | Notes |
|------------- | ------------- | ------------- | -------------|
| **action** | `string` | Action verb selecting the operation. | [Defaults to `undefined`] |
| **sessionId** | `string` | Session identifier obtained after login (required for user-scoped actions). | [Optional] [Defaults to `undefined`] |
| **ibfm** | `string` | Operator/company code (e.g. &#x60;TM000001&#x60;). | [Optional] [Defaults to `undefined`] |
| **base** | `string` | Encrypted payload used by realtime actions (data_bulletin, line_route). | [Optional] [Defaults to `undefined`] |
| **stationId** | `number` |  | [Optional] [Defaults to `undefined`] |
| **stationUid** | `number` |  | [Optional] [Defaults to `undefined`] |
| **lineNumber** | `string` |  | [Optional] [Defaults to `undefined`] |
| **lineNumberForDisplay** | `string` |  | [Optional] [Defaults to `undefined`] |
| **date** | `string` |  | [Optional] [Defaults to `undefined`] |
| **time** | `string` |  | [Optional] [Defaults to `undefined`] |
| **directionIdForDisplay** | `string` |  | [Optional] [Defaults to `undefined`] |
| **startStationId** | `number` |  | [Optional] [Defaults to `undefined`] |
| **stationFrom** | `number` |  | [Optional] [Defaults to `undefined`] |
| **stationTo** | `number` |  | [Optional] [Defaults to `undefined`] |
| **version** | `string` |  | [Optional] [Defaults to `undefined`] |

### Return type

[**V3ApiDispatcher200Response**](V3ApiDispatcher200Response.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

- **Content-Type**: `application/x-www-form-urlencoded`
- **Accept**: `application/json`


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **401** | Unauthorized — X-API-Integrity token and/or valid session required. |  -  |
| **200** | Action-dependent payload. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)

