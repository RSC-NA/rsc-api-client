# rscapi.CsvApi

All URIs are relative to */api/v1*

Method | HTTP request | Description
------------- | ------------- | -------------
[**csv_franchise_contracts_data_list**](CsvApi.md#csv_franchise_contracts_data_list) | **GET** /csv/franchise-contracts-data/ | 
[**csv_franchise_contracts_data_retrieve**](CsvApi.md#csv_franchise_contracts_data_retrieve) | **GET** /csv/franchise-contracts-data/{id}/ | 
[**csv_master_contracts_data_list**](CsvApi.md#csv_master_contracts_data_list) | **GET** /csv/master-contracts-data/ | 
[**csv_master_contracts_data_retrieve**](CsvApi.md#csv_master_contracts_data_retrieve) | **GET** /csv/master-contracts-data/{id}/ | 
[**csv_master_member_sheet_list**](CsvApi.md#csv_master_member_sheet_list) | **GET** /csv/master-member-sheet/ | 
[**csv_master_member_sheet_retrieve**](CsvApi.md#csv_master_member_sheet_retrieve) | **GET** /csv/master-member-sheet/{id}/ | 
[**csv_player_mmr_export_list**](CsvApi.md#csv_player_mmr_export_list) | **GET** /csv/player-mmr-export/ | 
[**csv_player_mmr_export_retrieve**](CsvApi.md#csv_player_mmr_export_retrieve) | **GET** /csv/player-mmr-export/{id}/ | 
[**csv_teams_contracts_data_list**](CsvApi.md#csv_teams_contracts_data_list) | **GET** /csv/teams-contracts-data/ | 
[**csv_teams_contracts_data_retrieve**](CsvApi.md#csv_teams_contracts_data_retrieve) | **GET** /csv/teams-contracts-data/{id}/ | 
[**csv_tracker_links_data_list**](CsvApi.md#csv_tracker_links_data_list) | **GET** /csv/tracker-links-data/ | 
[**csv_tracker_links_data_retrieve**](CsvApi.md#csv_tracker_links_data_retrieve) | **GET** /csv/tracker-links-data/{id}/ | 
[**csv_tracker_links_detailed_data_list**](CsvApi.md#csv_tracker_links_detailed_data_list) | **GET** /csv/tracker-links-detailed-data/ | 
[**csv_tracker_links_detailed_data_retrieve**](CsvApi.md#csv_tracker_links_detailed_data_retrieve) | **GET** /csv/tracker-links-detailed-data/{id}/ | 
[**csv_tracker_links_peaks_list**](CsvApi.md#csv_tracker_links_peaks_list) | **GET** /csv/tracker-links-peaks/ | 
[**csv_tracker_links_peaks_retrieve**](CsvApi.md#csv_tracker_links_peaks_retrieve) | **GET** /csv/tracker-links-peaks/{id}/ | 
[**csv_twos_master_member_sheet_list**](CsvApi.md#csv_twos_master_member_sheet_list) | **GET** /csv/twos-master-member-sheet/ | 
[**csv_twos_master_member_sheet_retrieve**](CsvApi.md#csv_twos_master_member_sheet_retrieve) | **GET** /csv/twos-master-member-sheet/{id}/ | 


# **csv_franchise_contracts_data_list**
> List[FranchiseContracts] csv_franchise_contracts_data_list(format=format, league=league)

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.franchise_contracts import FranchiseContracts
from rscapi.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/v1
# See configuration.py for a list of all supported configuration parameters.
configuration = rscapi.Configuration(
    host = "/api/v1"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: Api-Key
configuration.api_key['Api-Key'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['Api-Key'] = 'Bearer'

# Enter a context with an instance of the API client
async with rscapi.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = rscapi.CsvApi(api_client)
    format = 'format_example' # str |  (optional)
    league = 'league_example' # str | League name to search for franchises in. (Default: the default league) (optional)

    try:
        api_response = await api_instance.csv_franchise_contracts_data_list(format=format, league=league)
        print("The response of CsvApi->csv_franchise_contracts_data_list:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CsvApi->csv_franchise_contracts_data_list: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **format** | **str**|  | [optional] 
 **league** | **str**| League name to search for franchises in. (Default: the default league) | [optional] 

### Return type

[**List[FranchiseContracts]**](FranchiseContracts.md)

### Authorization

[Api-Key](../README.md#Api-Key)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/csv

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**4XX** | Client error |  -  |
**5XX** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **csv_franchise_contracts_data_retrieve**
> FranchiseContracts csv_franchise_contracts_data_retrieve(id, format=format)

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.franchise_contracts import FranchiseContracts
from rscapi.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/v1
# See configuration.py for a list of all supported configuration parameters.
configuration = rscapi.Configuration(
    host = "/api/v1"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: Api-Key
configuration.api_key['Api-Key'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['Api-Key'] = 'Bearer'

# Enter a context with an instance of the API client
async with rscapi.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = rscapi.CsvApi(api_client)
    id = 56 # int | A unique integer value identifying this franchise.
    format = 'format_example' # str |  (optional)

    try:
        api_response = await api_instance.csv_franchise_contracts_data_retrieve(id, format=format)
        print("The response of CsvApi->csv_franchise_contracts_data_retrieve:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CsvApi->csv_franchise_contracts_data_retrieve: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| A unique integer value identifying this franchise. | 
 **format** | **str**|  | [optional] 

### Return type

[**FranchiseContracts**](FranchiseContracts.md)

### Authorization

[Api-Key](../README.md#Api-Key)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/csv

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**4XX** | Client error |  -  |
**5XX** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **csv_master_contracts_data_list**
> List[MasterContracts] csv_master_contracts_data_list(format=format, league=league, season=season, season_number=season_number)

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.master_contracts import MasterContracts
from rscapi.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/v1
# See configuration.py for a list of all supported configuration parameters.
configuration = rscapi.Configuration(
    host = "/api/v1"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: Api-Key
configuration.api_key['Api-Key'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['Api-Key'] = 'Bearer'

# Enter a context with an instance of the API client
async with rscapi.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = rscapi.CsvApi(api_client)
    format = 'format_example' # str |  (optional)
    league = 'league_example' # str | League ID, or league name. (Default: the default league) (optional)
    season = 56 # int | Season ID, within the league. (Default: the league's current season) (optional)
    season_number = 56 # int | Season number, within the league. Ignored when `season` is given. (optional)

    try:
        api_response = await api_instance.csv_master_contracts_data_list(format=format, league=league, season=season, season_number=season_number)
        print("The response of CsvApi->csv_master_contracts_data_list:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CsvApi->csv_master_contracts_data_list: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **format** | **str**|  | [optional] 
 **league** | **str**| League ID, or league name. (Default: the default league) | [optional] 
 **season** | **int**| Season ID, within the league. (Default: the league&#39;s current season) | [optional] 
 **season_number** | **int**| Season number, within the league. Ignored when &#x60;season&#x60; is given. | [optional] 

### Return type

[**List[MasterContracts]**](MasterContracts.md)

### Authorization

[Api-Key](../README.md#Api-Key)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/csv

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**4XX** | Client error |  -  |
**5XX** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **csv_master_contracts_data_retrieve**
> MasterContracts csv_master_contracts_data_retrieve(id, format=format)

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.master_contracts import MasterContracts
from rscapi.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/v1
# See configuration.py for a list of all supported configuration parameters.
configuration = rscapi.Configuration(
    host = "/api/v1"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: Api-Key
configuration.api_key['Api-Key'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['Api-Key'] = 'Bearer'

# Enter a context with an instance of the API client
async with rscapi.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = rscapi.CsvApi(api_client)
    id = 56 # int | A unique integer value identifying this league player.
    format = 'format_example' # str |  (optional)

    try:
        api_response = await api_instance.csv_master_contracts_data_retrieve(id, format=format)
        print("The response of CsvApi->csv_master_contracts_data_retrieve:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CsvApi->csv_master_contracts_data_retrieve: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| A unique integer value identifying this league player. | 
 **format** | **str**|  | [optional] 

### Return type

[**MasterContracts**](MasterContracts.md)

### Authorization

[Api-Key](../README.md#Api-Key)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/csv

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**4XX** | Client error |  -  |
**5XX** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **csv_master_member_sheet_list**
> List[MasterMemberSheet] csv_master_member_sheet_list(format=format)

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.master_member_sheet import MasterMemberSheet
from rscapi.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/v1
# See configuration.py for a list of all supported configuration parameters.
configuration = rscapi.Configuration(
    host = "/api/v1"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: Api-Key
configuration.api_key['Api-Key'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['Api-Key'] = 'Bearer'

# Enter a context with an instance of the API client
async with rscapi.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = rscapi.CsvApi(api_client)
    format = 'format_example' # str |  (optional)

    try:
        api_response = await api_instance.csv_master_member_sheet_list(format=format)
        print("The response of CsvApi->csv_master_member_sheet_list:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CsvApi->csv_master_member_sheet_list: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **format** | **str**|  | [optional] 

### Return type

[**List[MasterMemberSheet]**](MasterMemberSheet.md)

### Authorization

[Api-Key](../README.md#Api-Key)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/csv

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**4XX** | Client error |  -  |
**5XX** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **csv_master_member_sheet_retrieve**
> MasterMemberSheet csv_master_member_sheet_retrieve(id, format=format)

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.master_member_sheet import MasterMemberSheet
from rscapi.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/v1
# See configuration.py for a list of all supported configuration parameters.
configuration = rscapi.Configuration(
    host = "/api/v1"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: Api-Key
configuration.api_key['Api-Key'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['Api-Key'] = 'Bearer'

# Enter a context with an instance of the API client
async with rscapi.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = rscapi.CsvApi(api_client)
    id = 56 # int | A unique integer value identifying this user.
    format = 'format_example' # str |  (optional)

    try:
        api_response = await api_instance.csv_master_member_sheet_retrieve(id, format=format)
        print("The response of CsvApi->csv_master_member_sheet_retrieve:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CsvApi->csv_master_member_sheet_retrieve: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| A unique integer value identifying this user. | 
 **format** | **str**|  | [optional] 

### Return type

[**MasterMemberSheet**](MasterMemberSheet.md)

### Authorization

[Api-Key](../README.md#Api-Key)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/csv

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**4XX** | Client error |  -  |
**5XX** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **csv_player_mmr_export_list**
> List[PlayerMMRExport] csv_player_mmr_export_list(format=format, league=league, season=season, season_id=season_id, season_number=season_number)

Current and base MMR for every player in one league season, highest MMR first.

The detail route takes a **Discord ID**, not a LeaguePlayer pk. Callers of this
export (the bot, the numbers committee) know players by Discord ID, and a
LeaguePlayer id is season-scoped so it is not an identifier anyone can hold onto.

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.player_mmr_export import PlayerMMRExport
from rscapi.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/v1
# See configuration.py for a list of all supported configuration parameters.
configuration = rscapi.Configuration(
    host = "/api/v1"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: Api-Key
configuration.api_key['Api-Key'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['Api-Key'] = 'Bearer'

# Enter a context with an instance of the API client
async with rscapi.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = rscapi.CsvApi(api_client)
    format = 'format_example' # str |  (optional)
    league = 56 # int | League ID. (Default: the default league) (optional)
    season = 56 # int | Season ID, within the league. (Default: the league's current season) (optional)
    season_id = 56 # int | Deprecated spelling of `season`. (optional)
    season_number = 56 # int | Season number, within the league. Ignored when `season` is given. (optional)

    try:
        api_response = await api_instance.csv_player_mmr_export_list(format=format, league=league, season=season, season_id=season_id, season_number=season_number)
        print("The response of CsvApi->csv_player_mmr_export_list:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CsvApi->csv_player_mmr_export_list: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **format** | **str**|  | [optional] 
 **league** | **int**| League ID. (Default: the default league) | [optional] 
 **season** | **int**| Season ID, within the league. (Default: the league&#39;s current season) | [optional] 
 **season_id** | **int**| Deprecated spelling of &#x60;season&#x60;. | [optional] 
 **season_number** | **int**| Season number, within the league. Ignored when &#x60;season&#x60; is given. | [optional] 

### Return type

[**List[PlayerMMRExport]**](PlayerMMRExport.md)

### Authorization

[Api-Key](../README.md#Api-Key)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/csv

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**4XX** | Client error |  -  |
**5XX** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **csv_player_mmr_export_retrieve**
> PlayerMMRExport csv_player_mmr_export_retrieve(id, format=format, league=league, season=season, season_id=season_id, season_number=season_number)

Current and base MMR for every player in one league season, highest MMR first.

The detail route takes a **Discord ID**, not a LeaguePlayer pk. Callers of this
export (the bot, the numbers committee) know players by Discord ID, and a
LeaguePlayer id is season-scoped so it is not an identifier anyone can hold onto.

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.player_mmr_export import PlayerMMRExport
from rscapi.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/v1
# See configuration.py for a list of all supported configuration parameters.
configuration = rscapi.Configuration(
    host = "/api/v1"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: Api-Key
configuration.api_key['Api-Key'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['Api-Key'] = 'Bearer'

# Enter a context with an instance of the API client
async with rscapi.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = rscapi.CsvApi(api_client)
    id = 56 # int | Discord ID of the player, not the LeaguePlayer primary key.
    format = 'format_example' # str |  (optional)
    league = 56 # int | League ID. (Default: the default league) (optional)
    season = 56 # int | Season ID, within the league. (Default: the league's current season) (optional)
    season_id = 56 # int | Deprecated spelling of `season`. (optional)
    season_number = 56 # int | Season number, within the league. Ignored when `season` is given. (optional)

    try:
        api_response = await api_instance.csv_player_mmr_export_retrieve(id, format=format, league=league, season=season, season_id=season_id, season_number=season_number)
        print("The response of CsvApi->csv_player_mmr_export_retrieve:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CsvApi->csv_player_mmr_export_retrieve: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| Discord ID of the player, not the LeaguePlayer primary key. | 
 **format** | **str**|  | [optional] 
 **league** | **int**| League ID. (Default: the default league) | [optional] 
 **season** | **int**| Season ID, within the league. (Default: the league&#39;s current season) | [optional] 
 **season_id** | **int**| Deprecated spelling of &#x60;season&#x60;. | [optional] 
 **season_number** | **int**| Season number, within the league. Ignored when &#x60;season&#x60; is given. | [optional] 

### Return type

[**PlayerMMRExport**](PlayerMMRExport.md)

### Authorization

[Api-Key](../README.md#Api-Key)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/csv

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**4XX** | Client error |  -  |
**5XX** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **csv_teams_contracts_data_list**
> List[TeamsContracts] csv_teams_contracts_data_list(league, format=format)

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.teams_contracts import TeamsContracts
from rscapi.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/v1
# See configuration.py for a list of all supported configuration parameters.
configuration = rscapi.Configuration(
    host = "/api/v1"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: Api-Key
configuration.api_key['Api-Key'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['Api-Key'] = 'Bearer'

# Enter a context with an instance of the API client
async with rscapi.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = rscapi.CsvApi(api_client)
    league = 'league_example' # str | League name.
    format = 'format_example' # str |  (optional)

    try:
        api_response = await api_instance.csv_teams_contracts_data_list(league, format=format)
        print("The response of CsvApi->csv_teams_contracts_data_list:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CsvApi->csv_teams_contracts_data_list: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **league** | **str**| League name. | 
 **format** | **str**|  | [optional] 

### Return type

[**List[TeamsContracts]**](TeamsContracts.md)

### Authorization

[Api-Key](../README.md#Api-Key)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/csv

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**4XX** | Client error |  -  |
**5XX** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **csv_teams_contracts_data_retrieve**
> TeamsContracts csv_teams_contracts_data_retrieve(id, format=format)

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.teams_contracts import TeamsContracts
from rscapi.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/v1
# See configuration.py for a list of all supported configuration parameters.
configuration = rscapi.Configuration(
    host = "/api/v1"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: Api-Key
configuration.api_key['Api-Key'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['Api-Key'] = 'Bearer'

# Enter a context with an instance of the API client
async with rscapi.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = rscapi.CsvApi(api_client)
    id = 56 # int | A unique integer value identifying this team.
    format = 'format_example' # str |  (optional)

    try:
        api_response = await api_instance.csv_teams_contracts_data_retrieve(id, format=format)
        print("The response of CsvApi->csv_teams_contracts_data_retrieve:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CsvApi->csv_teams_contracts_data_retrieve: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| A unique integer value identifying this team. | 
 **format** | **str**|  | [optional] 

### Return type

[**TeamsContracts**](TeamsContracts.md)

### Authorization

[Api-Key](../README.md#Api-Key)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/csv

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**4XX** | Client error |  -  |
**5XX** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **csv_tracker_links_data_list**
> List[TrackerLinksSheet] csv_tracker_links_data_list(format=format)

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.tracker_links_sheet import TrackerLinksSheet
from rscapi.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/v1
# See configuration.py for a list of all supported configuration parameters.
configuration = rscapi.Configuration(
    host = "/api/v1"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: Api-Key
configuration.api_key['Api-Key'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['Api-Key'] = 'Bearer'

# Enter a context with an instance of the API client
async with rscapi.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = rscapi.CsvApi(api_client)
    format = 'format_example' # str |  (optional)

    try:
        api_response = await api_instance.csv_tracker_links_data_list(format=format)
        print("The response of CsvApi->csv_tracker_links_data_list:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CsvApi->csv_tracker_links_data_list: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **format** | **str**|  | [optional] 

### Return type

[**List[TrackerLinksSheet]**](TrackerLinksSheet.md)

### Authorization

[Api-Key](../README.md#Api-Key)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/csv

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**4XX** | Client error |  -  |
**5XX** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **csv_tracker_links_data_retrieve**
> TrackerLinksSheet csv_tracker_links_data_retrieve(id, format=format)

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.tracker_links_sheet import TrackerLinksSheet
from rscapi.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/v1
# See configuration.py for a list of all supported configuration parameters.
configuration = rscapi.Configuration(
    host = "/api/v1"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: Api-Key
configuration.api_key['Api-Key'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['Api-Key'] = 'Bearer'

# Enter a context with an instance of the API client
async with rscapi.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = rscapi.CsvApi(api_client)
    id = 56 # int | A unique integer value identifying this tracker link.
    format = 'format_example' # str |  (optional)

    try:
        api_response = await api_instance.csv_tracker_links_data_retrieve(id, format=format)
        print("The response of CsvApi->csv_tracker_links_data_retrieve:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CsvApi->csv_tracker_links_data_retrieve: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| A unique integer value identifying this tracker link. | 
 **format** | **str**|  | [optional] 

### Return type

[**TrackerLinksSheet**](TrackerLinksSheet.md)

### Authorization

[Api-Key](../README.md#Api-Key)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/csv

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**4XX** | Client error |  -  |
**5XX** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **csv_tracker_links_detailed_data_list**
> List[TrackerLinksDetailedSheet] csv_tracker_links_detailed_data_list(discord_id=discord_id, format=format, is_active=is_active, member_name=member_name, status=status)

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.tracker_links_detailed_sheet import TrackerLinksDetailedSheet
from rscapi.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/v1
# See configuration.py for a list of all supported configuration parameters.
configuration = rscapi.Configuration(
    host = "/api/v1"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: Api-Key
configuration.api_key['Api-Key'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['Api-Key'] = 'Bearer'

# Enter a context with an instance of the API client
async with rscapi.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = rscapi.CsvApi(api_client)
    discord_id = 56 # int | Filter by Discord ID of the member. (optional)
    format = 'format_example' # str |  (optional)
    is_active = True # bool | Filter by active members only. (optional) (default to True)
    member_name = 'member_name_example' # str | Filter by RSC member name (case-insensitive). (optional)
    status = 'status_example' # str | Filter by tracker links status. (optional)

    try:
        api_response = await api_instance.csv_tracker_links_detailed_data_list(discord_id=discord_id, format=format, is_active=is_active, member_name=member_name, status=status)
        print("The response of CsvApi->csv_tracker_links_detailed_data_list:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CsvApi->csv_tracker_links_detailed_data_list: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **discord_id** | **int**| Filter by Discord ID of the member. | [optional] 
 **format** | **str**|  | [optional] 
 **is_active** | **bool**| Filter by active members only. | [optional] [default to True]
 **member_name** | **str**| Filter by RSC member name (case-insensitive). | [optional] 
 **status** | **str**| Filter by tracker links status. | [optional] 

### Return type

[**List[TrackerLinksDetailedSheet]**](TrackerLinksDetailedSheet.md)

### Authorization

[Api-Key](../README.md#Api-Key)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/csv

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**4XX** | Client error |  -  |
**5XX** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **csv_tracker_links_detailed_data_retrieve**
> TrackerLinksDetailedSheet csv_tracker_links_detailed_data_retrieve(id, format=format)

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.tracker_links_detailed_sheet import TrackerLinksDetailedSheet
from rscapi.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/v1
# See configuration.py for a list of all supported configuration parameters.
configuration = rscapi.Configuration(
    host = "/api/v1"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: Api-Key
configuration.api_key['Api-Key'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['Api-Key'] = 'Bearer'

# Enter a context with an instance of the API client
async with rscapi.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = rscapi.CsvApi(api_client)
    id = 56 # int | A unique integer value identifying this tracker link.
    format = 'format_example' # str |  (optional)

    try:
        api_response = await api_instance.csv_tracker_links_detailed_data_retrieve(id, format=format)
        print("The response of CsvApi->csv_tracker_links_detailed_data_retrieve:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CsvApi->csv_tracker_links_detailed_data_retrieve: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| A unique integer value identifying this tracker link. | 
 **format** | **str**|  | [optional] 

### Return type

[**TrackerLinksDetailedSheet**](TrackerLinksDetailedSheet.md)

### Authorization

[Api-Key](../README.md#Api-Key)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/csv

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**4XX** | Client error |  -  |
**5XX** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **csv_tracker_links_peaks_list**
> List[TrackerPeakRow] csv_tracker_links_peaks_list(pysonix_season, discord_id=discord_id, format=format, member_name=member_name, status=status)

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.tracker_peak_row import TrackerPeakRow
from rscapi.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/v1
# See configuration.py for a list of all supported configuration parameters.
configuration = rscapi.Configuration(
    host = "/api/v1"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: Api-Key
configuration.api_key['Api-Key'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['Api-Key'] = 'Bearer'

# Enter a context with an instance of the API client
async with rscapi.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = rscapi.CsvApi(api_client)
    pysonix_season = 56 # int | Psysonix season number to filter by.
    discord_id = 56 # int | Filter by Discord ID of the member. (optional)
    format = 'format_example' # str |  (optional)
    member_name = 'member_name_example' # str | Filter by RSC member name (case-insensitive). (optional)
    status = 'status_example' # str | Filter by tracker links status. (optional)

    try:
        api_response = await api_instance.csv_tracker_links_peaks_list(pysonix_season, discord_id=discord_id, format=format, member_name=member_name, status=status)
        print("The response of CsvApi->csv_tracker_links_peaks_list:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CsvApi->csv_tracker_links_peaks_list: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **pysonix_season** | **int**| Psysonix season number to filter by. | 
 **discord_id** | **int**| Filter by Discord ID of the member. | [optional] 
 **format** | **str**|  | [optional] 
 **member_name** | **str**| Filter by RSC member name (case-insensitive). | [optional] 
 **status** | **str**| Filter by tracker links status. | [optional] 

### Return type

[**List[TrackerPeakRow]**](TrackerPeakRow.md)

### Authorization

[Api-Key](../README.md#Api-Key)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/csv

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**4XX** | Client error |  -  |
**5XX** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **csv_tracker_links_peaks_retrieve**
> TrackerPeakRow csv_tracker_links_peaks_retrieve(id, pysonix_season, format=format)

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.tracker_peak_row import TrackerPeakRow
from rscapi.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/v1
# See configuration.py for a list of all supported configuration parameters.
configuration = rscapi.Configuration(
    host = "/api/v1"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: Api-Key
configuration.api_key['Api-Key'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['Api-Key'] = 'Bearer'

# Enter a context with an instance of the API client
async with rscapi.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = rscapi.CsvApi(api_client)
    id = 56 # int | A unique integer value identifying this tracker link.
    pysonix_season = 56 # int | Psysonix season number to filter by.
    format = 'format_example' # str |  (optional)

    try:
        api_response = await api_instance.csv_tracker_links_peaks_retrieve(id, pysonix_season, format=format)
        print("The response of CsvApi->csv_tracker_links_peaks_retrieve:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CsvApi->csv_tracker_links_peaks_retrieve: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| A unique integer value identifying this tracker link. | 
 **pysonix_season** | **int**| Psysonix season number to filter by. | 
 **format** | **str**|  | [optional] 

### Return type

[**TrackerPeakRow**](TrackerPeakRow.md)

### Authorization

[Api-Key](../README.md#Api-Key)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/csv

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**4XX** | Client error |  -  |
**5XX** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **csv_twos_master_member_sheet_list**
> List[TwosMasterMemberSheet] csv_twos_master_member_sheet_list(format=format)

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.twos_master_member_sheet import TwosMasterMemberSheet
from rscapi.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/v1
# See configuration.py for a list of all supported configuration parameters.
configuration = rscapi.Configuration(
    host = "/api/v1"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: Api-Key
configuration.api_key['Api-Key'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['Api-Key'] = 'Bearer'

# Enter a context with an instance of the API client
async with rscapi.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = rscapi.CsvApi(api_client)
    format = 'format_example' # str |  (optional)

    try:
        api_response = await api_instance.csv_twos_master_member_sheet_list(format=format)
        print("The response of CsvApi->csv_twos_master_member_sheet_list:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CsvApi->csv_twos_master_member_sheet_list: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **format** | **str**|  | [optional] 

### Return type

[**List[TwosMasterMemberSheet]**](TwosMasterMemberSheet.md)

### Authorization

[Api-Key](../README.md#Api-Key)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/csv

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**4XX** | Client error |  -  |
**5XX** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **csv_twos_master_member_sheet_retrieve**
> TwosMasterMemberSheet csv_twos_master_member_sheet_retrieve(id, format=format)

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.twos_master_member_sheet import TwosMasterMemberSheet
from rscapi.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/v1
# See configuration.py for a list of all supported configuration parameters.
configuration = rscapi.Configuration(
    host = "/api/v1"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: Api-Key
configuration.api_key['Api-Key'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['Api-Key'] = 'Bearer'

# Enter a context with an instance of the API client
async with rscapi.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = rscapi.CsvApi(api_client)
    id = 56 # int | A unique integer value identifying this user.
    format = 'format_example' # str |  (optional)

    try:
        api_response = await api_instance.csv_twos_master_member_sheet_retrieve(id, format=format)
        print("The response of CsvApi->csv_twos_master_member_sheet_retrieve:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CsvApi->csv_twos_master_member_sheet_retrieve: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| A unique integer value identifying this user. | 
 **format** | **str**|  | [optional] 

### Return type

[**TwosMasterMemberSheet**](TwosMasterMemberSheet.md)

### Authorization

[Api-Key](../README.md#Api-Key)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, text/csv

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**4XX** | Client error |  -  |
**5XX** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

