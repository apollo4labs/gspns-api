# WalletCardsApi

All URIs are relative to *https://online.nsmart.rs*

| Method | HTTP request | Description |
|------------- | ------------- | -------------|
| [**addOrConnectCardDeprecated**](WalletCardsApi.md#addorconnectcarddeprecated) | **POST** /publicapi/v1/rest_options/android_add_or_connect_card.php | Deprecated — returns 404 |
| [**additionalOptionsDeprecated**](WalletCardsApi.md#additionaloptionsdeprecated) | **POST** /publicapi/v1/rest_options/android_additional_options.php | Deprecated — returns 404 |
| [**additionalSettingsDeprecated**](WalletCardsApi.md#additionalsettingsdeprecated) | **POST** /publicapi/v1/rest_options/android_additional_settings.php | Deprecated — returns 404 |
| [**prepaidCardsLogDeprecated**](WalletCardsApi.md#prepaidcardslogdeprecated) | **POST** /publicapi/v1/rest_options/android_prepaid_cards_log_online.php | Deprecated — returns 404 |



## addOrConnectCardDeprecated

> addOrConnectCardDeprecated()

Deprecated — returns 404

The server no longer routes this path; requests get HTTP 404 with an empty JSON array body. The NSmart app uses the unified v3 endpoint (&#x60;/publicapi/v3/api.php&#x60;). 

### Example

```ts
import {
  Configuration,
  WalletCardsApi,
} from '';
import type { AddOrConnectCardDeprecatedRequest } from '';

async function example() {
  console.log("🚀 Testing  SDK...");
  const config = new Configuration({ 
    // To configure API key authorization: ApiKeyAuth
    apiKey: "YOUR API KEY",
  });
  const api = new WalletCardsApi(config);

  try {
    const data = await api.addOrConnectCardDeprecated();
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


## additionalOptionsDeprecated

> additionalOptionsDeprecated()

Deprecated — returns 404

The server no longer routes this path; requests get HTTP 404 with an empty JSON array body. The NSmart app uses the unified v3 endpoint (&#x60;/publicapi/v3/api.php&#x60;). 

### Example

```ts
import {
  Configuration,
  WalletCardsApi,
} from '';
import type { AdditionalOptionsDeprecatedRequest } from '';

async function example() {
  console.log("🚀 Testing  SDK...");
  const config = new Configuration({ 
    // To configure API key authorization: ApiKeyAuth
    apiKey: "YOUR API KEY",
  });
  const api = new WalletCardsApi(config);

  try {
    const data = await api.additionalOptionsDeprecated();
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


## additionalSettingsDeprecated

> additionalSettingsDeprecated()

Deprecated — returns 404

The server no longer routes this path; requests get HTTP 404 with an empty JSON array body. The NSmart app uses the unified v3 endpoint (&#x60;/publicapi/v3/api.php&#x60;). 

### Example

```ts
import {
  Configuration,
  WalletCardsApi,
} from '';
import type { AdditionalSettingsDeprecatedRequest } from '';

async function example() {
  console.log("🚀 Testing  SDK...");
  const config = new Configuration({ 
    // To configure API key authorization: ApiKeyAuth
    apiKey: "YOUR API KEY",
  });
  const api = new WalletCardsApi(config);

  try {
    const data = await api.additionalSettingsDeprecated();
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


## prepaidCardsLogDeprecated

> prepaidCardsLogDeprecated()

Deprecated — returns 404

The server no longer routes this path; requests get HTTP 404 with an empty JSON array body. The NSmart app uses the unified v3 endpoint (&#x60;/publicapi/v3/api.php&#x60;). 

### Example

```ts
import {
  Configuration,
  WalletCardsApi,
} from '';
import type { PrepaidCardsLogDeprecatedRequest } from '';

async function example() {
  console.log("🚀 Testing  SDK...");
  const config = new Configuration({ 
    // To configure API key authorization: ApiKeyAuth
    apiKey: "YOUR API KEY",
  });
  const api = new WalletCardsApi(config);

  try {
    const data = await api.prepaidCardsLogDeprecated();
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

