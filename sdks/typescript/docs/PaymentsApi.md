# PaymentsApi

All URIs are relative to *https://online.nsmart.rs*

| Method | HTTP request | Description |
|------------- | ------------- | -------------|
| [**allsecurePaymentDeprecated**](PaymentsApi.md#allsecurepaymentdeprecated) | **POST** /publicapi/v1/rest_options/android_allsecure.php | Deprecated — returns 404 |



## allsecurePaymentDeprecated

> allsecurePaymentDeprecated()

Deprecated — returns 404

The server no longer routes this path; requests get HTTP 404 with an empty JSON array body. The NSmart app uses the unified v3 endpoint (&#x60;/publicapi/v3/api.php&#x60;). 

### Example

```ts
import {
  Configuration,
  PaymentsApi,
} from '';
import type { AllsecurePaymentDeprecatedRequest } from '';

async function example() {
  console.log("🚀 Testing  SDK...");
  const config = new Configuration({ 
    // To configure API key authorization: ApiKeyAuth
    apiKey: "YOUR API KEY",
  });
  const api = new PaymentsApi(config);

  try {
    const data = await api.allsecurePaymentDeprecated();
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
| **404** | Not Found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)

