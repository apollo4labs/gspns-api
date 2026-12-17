# \NetworkAPI

All URIs are relative to *https://online.nsmart.rs*

Method | HTTP request | Description
------------- | ------------- | -------------
[**GetNetwork**](NetworkAPI.md#GetNetwork) | **Post** /publicapi/v1/networkextended.php | Get the full transport network (cities with stations)
[**GetNetworkGet**](NetworkAPI.md#GetNetworkGet) | **Get** /publicapi/v1/networkextended.php | Get the transport network (GET variant, no parameters)
[**V3ApiDispatcher**](NetworkAPI.md#V3ApiDispatcher) | **Post** /publicapi/v3/api.php | Unified NSmart API dispatcher (v3)



## GetNetwork

> Network GetNetwork(ctx).GetNetworkRequest(getNetworkRequest).Execute()

Get the full transport network (cities with stations)



### Example

```go
package main

import (
	"context"
	"fmt"
	"os"
	openapiclient "github.com/GIT_USER_ID/GIT_REPO_ID"
)

func main() {
	getNetworkRequest := *openapiclient.NewGetNetworkRequest("Action_example") // GetNetworkRequest | 

	configuration := openapiclient.NewConfiguration()
	apiClient := openapiclient.NewAPIClient(configuration)
	resp, r, err := apiClient.NetworkAPI.GetNetwork(context.Background()).GetNetworkRequest(getNetworkRequest).Execute()
	if err != nil {
		fmt.Fprintf(os.Stderr, "Error when calling `NetworkAPI.GetNetwork``: %v\n", err)
		fmt.Fprintf(os.Stderr, "Full HTTP response: %v\n", r)
	}
	// response from `GetNetwork`: Network
	fmt.Fprintf(os.Stdout, "Response from `NetworkAPI.GetNetwork`: %v\n", resp)
}
```

### Path Parameters



### Other Parameters

Other parameters are passed through a pointer to a apiGetNetworkRequest struct via the builder pattern


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **getNetworkRequest** | [**GetNetworkRequest**](GetNetworkRequest.md) |  | 

### Return type

[**Network**](Network.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

- **Content-Type**: application/json
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints)
[[Back to Model list]](../README.md#documentation-for-models)
[[Back to README]](../README.md)


## GetNetworkGet

> Network GetNetworkGet(ctx).Execute()

Get the transport network (GET variant, no parameters)



### Example

```go
package main

import (
	"context"
	"fmt"
	"os"
	openapiclient "github.com/GIT_USER_ID/GIT_REPO_ID"
)

func main() {

	configuration := openapiclient.NewConfiguration()
	apiClient := openapiclient.NewAPIClient(configuration)
	resp, r, err := apiClient.NetworkAPI.GetNetworkGet(context.Background()).Execute()
	if err != nil {
		fmt.Fprintf(os.Stderr, "Error when calling `NetworkAPI.GetNetworkGet``: %v\n", err)
		fmt.Fprintf(os.Stderr, "Full HTTP response: %v\n", r)
	}
	// response from `GetNetworkGet`: Network
	fmt.Fprintf(os.Stdout, "Response from `NetworkAPI.GetNetworkGet`: %v\n", resp)
}
```

### Path Parameters

This endpoint does not need any parameter.

### Other Parameters

Other parameters are passed through a pointer to a apiGetNetworkGetRequest struct via the builder pattern


### Return type

[**Network**](Network.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints)
[[Back to Model list]](../README.md#documentation-for-models)
[[Back to README]](../README.md)


## V3ApiDispatcher

> V3ApiDispatcher200Response V3ApiDispatcher(ctx).Action(action).SessionId(sessionId).Ibfm(ibfm).Base(base).StationId(stationId).StationUid(stationUid).LineNumber(lineNumber).LineNumberForDisplay(lineNumberForDisplay).Date(date).Time(time).DirectionIdForDisplay(directionIdForDisplay).StartStationId(startStationId).StationFrom(stationFrom).StationTo(stationTo).Version(version).Execute()

Unified NSmart API dispatcher (v3)



### Example

```go
package main

import (
	"context"
	"fmt"
	"os"
	openapiclient "github.com/GIT_USER_ID/GIT_REPO_ID"
)

func main() {
	action := "action_example" // string | Action verb selecting the operation.
	sessionId := "sessionId_example" // string | Session identifier obtained after login (required for user-scoped actions). (optional)
	ibfm := "ibfm_example" // string | Operator/company code (e.g. `TM000001`). (optional)
	base := "base_example" // string | Encrypted payload used by realtime actions (data_bulletin, line_route). (optional)
	stationId := int32(56) // int32 |  (optional)
	stationUid := int32(56) // int32 |  (optional)
	lineNumber := "lineNumber_example" // string |  (optional)
	lineNumberForDisplay := "lineNumberForDisplay_example" // string |  (optional)
	date := "date_example" // string |  (optional)
	time := "time_example" // string |  (optional)
	directionIdForDisplay := "directionIdForDisplay_example" // string |  (optional)
	startStationId := int32(56) // int32 |  (optional)
	stationFrom := int32(56) // int32 |  (optional)
	stationTo := int32(56) // int32 |  (optional)
	version := "version_example" // string |  (optional)

	configuration := openapiclient.NewConfiguration()
	apiClient := openapiclient.NewAPIClient(configuration)
	resp, r, err := apiClient.NetworkAPI.V3ApiDispatcher(context.Background()).Action(action).SessionId(sessionId).Ibfm(ibfm).Base(base).StationId(stationId).StationUid(stationUid).LineNumber(lineNumber).LineNumberForDisplay(lineNumberForDisplay).Date(date).Time(time).DirectionIdForDisplay(directionIdForDisplay).StartStationId(startStationId).StationFrom(stationFrom).StationTo(stationTo).Version(version).Execute()
	if err != nil {
		fmt.Fprintf(os.Stderr, "Error when calling `NetworkAPI.V3ApiDispatcher``: %v\n", err)
		fmt.Fprintf(os.Stderr, "Full HTTP response: %v\n", r)
	}
	// response from `V3ApiDispatcher`: V3ApiDispatcher200Response
	fmt.Fprintf(os.Stdout, "Response from `NetworkAPI.V3ApiDispatcher`: %v\n", resp)
}
```

### Path Parameters



### Other Parameters

Other parameters are passed through a pointer to a apiV3ApiDispatcherRequest struct via the builder pattern


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **action** | **string** | Action verb selecting the operation. | 
 **sessionId** | **string** | Session identifier obtained after login (required for user-scoped actions). | 
 **ibfm** | **string** | Operator/company code (e.g. &#x60;TM000001&#x60;). | 
 **base** | **string** | Encrypted payload used by realtime actions (data_bulletin, line_route). | 
 **stationId** | **int32** |  | 
 **stationUid** | **int32** |  | 
 **lineNumber** | **string** |  | 
 **lineNumberForDisplay** | **string** |  | 
 **date** | **string** |  | 
 **time** | **string** |  | 
 **directionIdForDisplay** | **string** |  | 
 **startStationId** | **int32** |  | 
 **stationFrom** | **int32** |  | 
 **stationTo** | **int32** |  | 
 **version** | **string** |  | 

### Return type

[**V3ApiDispatcher200Response**](V3ApiDispatcher200Response.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

- **Content-Type**: application/x-www-form-urlencoded
- **Accept**: application/json

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints)
[[Back to Model list]](../README.md#documentation-for-models)
[[Back to README]](../README.md)

