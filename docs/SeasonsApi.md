# rscapi.SeasonsApi

All URIs are relative to */api/v1*

Method | HTTP request | Description
------------- | ------------- | -------------
[**seasons_activity_check_list**](SeasonsApi.md#seasons_activity_check_list) | **GET** /seasons/activity_check/ | 
[**seasons_activity_check_retrieve**](SeasonsApi.md#seasons_activity_check_retrieve) | **GET** /seasons/activity_check/{id}/ | 
[**seasons_activity_check_rounds_create**](SeasonsApi.md#seasons_activity_check_rounds_create) | **POST** /seasons/activity_check_rounds/ | 
[**seasons_activity_check_rounds_list**](SeasonsApi.md#seasons_activity_check_rounds_list) | **GET** /seasons/activity_check_rounds/ | 
[**seasons_activity_check_rounds_retrieve**](SeasonsApi.md#seasons_activity_check_rounds_retrieve) | **GET** /seasons/activity_check_rounds/{id}/ | 
[**seasons_create**](SeasonsApi.md#seasons_create) | **POST** /seasons/ | 
[**seasons_dates_retrieve**](SeasonsApi.md#seasons_dates_retrieve) | **GET** /seasons/{id}/dates/ | 
[**seasons_deadlines_retrieve**](SeasonsApi.md#seasons_deadlines_retrieve) | **GET** /seasons/{id}/deadlines/ | 
[**seasons_destroy**](SeasonsApi.md#seasons_destroy) | **DELETE** /seasons/{id}/ | 
[**seasons_franchise_standings_list**](SeasonsApi.md#seasons_franchise_standings_list) | **GET** /seasons/{id}/franchise_standings/ | 
[**seasons_league_season_retrieve**](SeasonsApi.md#seasons_league_season_retrieve) | **GET** /seasons/league_season/ | 
[**seasons_list**](SeasonsApi.md#seasons_list) | **GET** /seasons/ | 
[**seasons_partial_update**](SeasonsApi.md#seasons_partial_update) | **PATCH** /seasons/{id}/ | 
[**seasons_player_intents_list**](SeasonsApi.md#seasons_player_intents_list) | **GET** /seasons/{id}/player_intents/ | 
[**seasons_retrieve**](SeasonsApi.md#seasons_retrieve) | **GET** /seasons/{id}/ | 
[**seasons_signup_season_retrieve**](SeasonsApi.md#seasons_signup_season_retrieve) | **GET** /seasons/signup_season/ | 
[**seasons_update**](SeasonsApi.md#seasons_update) | **PUT** /seasons/{id}/ | 


# **seasons_activity_check_list**
> PaginatedActivityCheckList seasons_activity_check_list(completed=completed, discord_id=discord_id, kind=kind, league=league, limit=limit, missing=missing, offset=offset, returning_status=returning_status, round=round, season=season, season_number=season_number, state=state)

List all activity checks for a given season.

Without `round` or `kind` this lists the pre-draft check. Pass `round` (or
`kind=M1`/`kind=M2`) for a mid-season check. For the current season, a pending
pre-draft check is created for every draft-eligible player who has none yet.
Past seasons are read-only.

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.paginated_activity_check_list import PaginatedActivityCheckList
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
    api_instance = rscapi.SeasonsApi(api_client)
    completed = True # bool | Check has been completed or not. (optional)
    discord_id = 56 # int | Discord ID of player intent to search for. (optional)
    kind = 'kind_example' # str | Round kind: PD (pre-draft), M1 or M2 (mid-season, rule 5.6.9). (Default: PD, unless round is given) (optional)
    league = 56 # int | League ID. (Default: the default league) (optional)
    limit = 56 # int | Number of results to return per page. (optional)
    missing = True # bool | If the player has responded or not. (optional)
    offset = 56 # int | The initial index from which to return the results. (optional)
    returning_status = True # bool | If the player is returning or not. (optional)
    round = 56 # int | Activity check round ID. Pins the league and season. (optional)
    season = 56 # int | Season ID (E.g: 8). (Default: the league's current season) (optional)
    season_number = 56 # int | Season number to search for. (E.g: 18) (optional)
    state = 'state_example' # str | Check state: PN pending, RS responded, IN inactive, LT late (placed on waivers), EX left free agency. (optional)

    try:
        api_response = await api_instance.seasons_activity_check_list(completed=completed, discord_id=discord_id, kind=kind, league=league, limit=limit, missing=missing, offset=offset, returning_status=returning_status, round=round, season=season, season_number=season_number, state=state)
        print("The response of SeasonsApi->seasons_activity_check_list:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SeasonsApi->seasons_activity_check_list: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **completed** | **bool**| Check has been completed or not. | [optional] 
 **discord_id** | **int**| Discord ID of player intent to search for. | [optional] 
 **kind** | **str**| Round kind: PD (pre-draft), M1 or M2 (mid-season, rule 5.6.9). (Default: PD, unless round is given) | [optional] 
 **league** | **int**| League ID. (Default: the default league) | [optional] 
 **limit** | **int**| Number of results to return per page. | [optional] 
 **missing** | **bool**| If the player has responded or not. | [optional] 
 **offset** | **int**| The initial index from which to return the results. | [optional] 
 **returning_status** | **bool**| If the player is returning or not. | [optional] 
 **round** | **int**| Activity check round ID. Pins the league and season. | [optional] 
 **season** | **int**| Season ID (E.g: 8). (Default: the league&#39;s current season) | [optional] 
 **season_number** | **int**| Season number to search for. (E.g: 18) | [optional] 
 **state** | **str**| Check state: PN pending, RS responded, IN inactive, LT late (placed on waivers), EX left free agency. | [optional] 

### Return type

[**PaginatedActivityCheckList**](PaginatedActivityCheckList.md)

### Authorization

[Api-Key](../README.md#Api-Key)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**4XX** | Client error |  -  |
**5XX** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **seasons_activity_check_retrieve**
> ActivityCheck seasons_activity_check_retrieve(id)

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.activity_check import ActivityCheck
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
    api_instance = rscapi.SeasonsApi(api_client)
    id = 56 # int | A unique integer value identifying this activity check.

    try:
        api_response = await api_instance.seasons_activity_check_retrieve(id)
        print("The response of SeasonsApi->seasons_activity_check_retrieve:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SeasonsApi->seasons_activity_check_retrieve: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| A unique integer value identifying this activity check. | 

### Return type

[**ActivityCheck**](ActivityCheck.md)

### Authorization

[Api-Key](../README.md#Api-Key)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**4XX** | Client error |  -  |
**5XX** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **seasons_activity_check_rounds_create**
> ActivityCheckRoundDetail seasons_activity_check_rounds_create(activity_check_round_open)

Open mid-season activity check M1 or M2 (rule 5.6.9) for the league's current
season. Every free agent is checked. They have 5 days to answer through the member
activity check endpoint; a free agent who does not is marked inactive, and an answer
within 2 weeks of opening puts them on waivers. The executor must be a league admin.

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.activity_check_round_detail import ActivityCheckRoundDetail
from rscapi.models.activity_check_round_open import ActivityCheckRoundOpen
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
    api_instance = rscapi.SeasonsApi(api_client)
    activity_check_round_open = rscapi.ActivityCheckRoundOpen() # ActivityCheckRoundOpen | 

    try:
        api_response = await api_instance.seasons_activity_check_rounds_create(activity_check_round_open)
        print("The response of SeasonsApi->seasons_activity_check_rounds_create:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SeasonsApi->seasons_activity_check_rounds_create: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **activity_check_round_open** | [**ActivityCheckRoundOpen**](ActivityCheckRoundOpen.md)|  | 

### Return type

[**ActivityCheckRoundDetail**](ActivityCheckRoundDetail.md)

### Authorization

[Api-Key](../README.md#Api-Key)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** |  |  -  |
**400** |  |  -  |
**403** |  |  -  |
**404** |  |  -  |
**409** |  |  -  |
**4XX** | Client error |  -  |
**5XX** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **seasons_activity_check_rounds_list**
> List[ActivityCheckRound] seasons_activity_check_rounds_list(kind=kind, league=league, season=season, season_number=season_number)

List a season's activity check rounds: the pre-draft check and mid-season checks
1 and 2 (rule 5.6.9), with each round's state counts.

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.activity_check_round import ActivityCheckRound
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
    api_instance = rscapi.SeasonsApi(api_client)
    kind = 'kind_example' # str | Round kind: PD (pre-draft), M1 or M2 (mid-season, rule 5.6.9). (optional)
    league = 56 # int | League ID. (Default: the default league) (optional)
    season = 56 # int | Season ID (E.g: 8). (Default: the league's current season) (optional)
    season_number = 56 # int | Season number to search for. (E.g: 18) (optional)

    try:
        api_response = await api_instance.seasons_activity_check_rounds_list(kind=kind, league=league, season=season, season_number=season_number)
        print("The response of SeasonsApi->seasons_activity_check_rounds_list:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SeasonsApi->seasons_activity_check_rounds_list: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **kind** | **str**| Round kind: PD (pre-draft), M1 or M2 (mid-season, rule 5.6.9). | [optional] 
 **league** | **int**| League ID. (Default: the default league) | [optional] 
 **season** | **int**| Season ID (E.g: 8). (Default: the league&#39;s current season) | [optional] 
 **season_number** | **int**| Season number to search for. (E.g: 18) | [optional] 

### Return type

[**List[ActivityCheckRound]**](ActivityCheckRound.md)

### Authorization

[Api-Key](../README.md#Api-Key)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**4XX** | Client error |  -  |
**5XX** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **seasons_activity_check_rounds_retrieve**
> ActivityCheckRoundDetail seasons_activity_check_rounds_retrieve(id)

One activity check round. A mid-season round adds `tiers`: each tier's answers
beside its live free agent pool and rule 5.6.10's one-FA-per-two-teams floor.

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.activity_check_round_detail import ActivityCheckRoundDetail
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
    api_instance = rscapi.SeasonsApi(api_client)
    id = 56 # int | A unique integer value identifying this activity check round.

    try:
        api_response = await api_instance.seasons_activity_check_rounds_retrieve(id)
        print("The response of SeasonsApi->seasons_activity_check_rounds_retrieve:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SeasonsApi->seasons_activity_check_rounds_retrieve: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| A unique integer value identifying this activity check round. | 

### Return type

[**ActivityCheckRoundDetail**](ActivityCheckRoundDetail.md)

### Authorization

[Api-Key](../README.md#Api-Key)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**4XX** | Client error |  -  |
**5XX** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **seasons_create**
> Season seasons_create(season_write)

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.season import Season
from rscapi.models.season_write import SeasonWrite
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
    api_instance = rscapi.SeasonsApi(api_client)
    season_write = rscapi.SeasonWrite() # SeasonWrite | 

    try:
        api_response = await api_instance.seasons_create(season_write)
        print("The response of SeasonsApi->seasons_create:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SeasonsApi->seasons_create: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **season_write** | [**SeasonWrite**](SeasonWrite.md)|  | 

### Return type

[**Season**](Season.md)

### Authorization

[Api-Key](../README.md#Api-Key)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** |  |  -  |
**4XX** | Client error |  -  |
**5XX** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **seasons_dates_retrieve**
> SeasonDates seasons_dates_retrieve(id)

Every date of the season the ?dates post shows: stored season dates, dates the rulebook derives from them, and admin-entered events. A date whose inputs are not stored yet is null.

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.season_dates import SeasonDates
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
    api_instance = rscapi.SeasonsApi(api_client)
    id = 56 # int | A unique integer value identifying this season.

    try:
        api_response = await api_instance.seasons_dates_retrieve(id)
        print("The response of SeasonsApi->seasons_dates_retrieve:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SeasonsApi->seasons_dates_retrieve: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| A unique integer value identifying this season. | 

### Return type

[**SeasonDates**](SeasonDates.md)

### Authorization

[Api-Key](../README.md#Api-Key)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**404** |  |  -  |
**4XX** | Client error |  -  |
**5XX** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **seasons_deadlines_retrieve**
> SeasonDeadlines seasons_deadlines_retrieve(id)

Every rulebook deadline the ?deadlines post shows, in relative words and as this season's times.

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.season_deadlines import SeasonDeadlines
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
    api_instance = rscapi.SeasonsApi(api_client)
    id = 56 # int | A unique integer value identifying this season.

    try:
        api_response = await api_instance.seasons_deadlines_retrieve(id)
        print("The response of SeasonsApi->seasons_deadlines_retrieve:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SeasonsApi->seasons_deadlines_retrieve: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| A unique integer value identifying this season. | 

### Return type

[**SeasonDeadlines**](SeasonDeadlines.md)

### Authorization

[Api-Key](../README.md#Api-Key)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**404** |  |  -  |
**4XX** | Client error |  -  |
**5XX** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **seasons_destroy**
> seasons_destroy(id)

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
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
    api_instance = rscapi.SeasonsApi(api_client)
    id = 56 # int | A unique integer value identifying this season.

    try:
        await api_instance.seasons_destroy(id)
    except Exception as e:
        print("Exception when calling SeasonsApi->seasons_destroy: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| A unique integer value identifying this season. | 

### Return type

void (empty response body)

### Authorization

[Api-Key](../README.md#Api-Key)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**204** | No response body |  -  |
**4XX** | Client error |  -  |
**5XX** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **seasons_franchise_standings_list**
> List[FranchiseStandings] seasons_franchise_standings_list(id)

Get franchise standings for a given season

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.franchise_standings import FranchiseStandings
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
    api_instance = rscapi.SeasonsApi(api_client)
    id = 56 # int | A unique integer value identifying this season.

    try:
        api_response = await api_instance.seasons_franchise_standings_list(id)
        print("The response of SeasonsApi->seasons_franchise_standings_list:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SeasonsApi->seasons_franchise_standings_list: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| A unique integer value identifying this season. | 

### Return type

[**List[FranchiseStandings]**](FranchiseStandings.md)

### Authorization

[Api-Key](../README.md#Api-Key)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**4XX** | Client error |  -  |
**5XX** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **seasons_league_season_retrieve**
> Season seasons_league_season_retrieve(league=league)

Get current season for a given league.

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.season import Season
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
    api_instance = rscapi.SeasonsApi(api_client)
    league = 56 # int | League ID. (Default: the default league) (optional)

    try:
        api_response = await api_instance.seasons_league_season_retrieve(league=league)
        print("The response of SeasonsApi->seasons_league_season_retrieve:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SeasonsApi->seasons_league_season_retrieve: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **league** | **int**| League ID. (Default: the default league) | [optional] 

### Return type

[**Season**](Season.md)

### Authorization

[Api-Key](../README.md#Api-Key)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**404** |  |  -  |
**4XX** | Client error |  -  |
**5XX** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **seasons_list**
> List[Season] seasons_list(current=current, league=league, number=number)

Get list of seasons.

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.season import Season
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
    api_instance = rscapi.SeasonsApi(api_client)
    current = True # bool | If true, only return the current season(s). (optional)
    league = 56 # int | ID of league to filter seasons by. (optional)
    number = 56 # int | Season number to filter seasons by. (optional)

    try:
        api_response = await api_instance.seasons_list(current=current, league=league, number=number)
        print("The response of SeasonsApi->seasons_list:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SeasonsApi->seasons_list: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **current** | **bool**| If true, only return the current season(s). | [optional] 
 **league** | **int**| ID of league to filter seasons by. | [optional] 
 **number** | **int**| Season number to filter seasons by. | [optional] 

### Return type

[**List[Season]**](Season.md)

### Authorization

[Api-Key](../README.md#Api-Key)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**4XX** | Client error |  -  |
**5XX** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **seasons_partial_update**
> Season seasons_partial_update(id, patched_season_write=patched_season_write)

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.patched_season_write import PatchedSeasonWrite
from rscapi.models.season import Season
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
    api_instance = rscapi.SeasonsApi(api_client)
    id = 56 # int | A unique integer value identifying this season.
    patched_season_write = rscapi.PatchedSeasonWrite() # PatchedSeasonWrite |  (optional)

    try:
        api_response = await api_instance.seasons_partial_update(id, patched_season_write=patched_season_write)
        print("The response of SeasonsApi->seasons_partial_update:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SeasonsApi->seasons_partial_update: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| A unique integer value identifying this season. | 
 **patched_season_write** | [**PatchedSeasonWrite**](PatchedSeasonWrite.md)|  | [optional] 

### Return type

[**Season**](Season.md)

### Authorization

[Api-Key](../README.md#Api-Key)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**4XX** | Client error |  -  |
**5XX** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **seasons_player_intents_list**
> List[IntentToPlay] seasons_player_intents_list(id, discord_id=discord_id, missing=missing, returning=returning)

Get player intents for a specific season

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.intent_to_play import IntentToPlay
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
    api_instance = rscapi.SeasonsApi(api_client)
    id = 56 # int | A unique integer value identifying this season.
    discord_id = 56 # int |  (optional)
    missing = True # bool |  (optional)
    returning = True # bool |  (optional)

    try:
        api_response = await api_instance.seasons_player_intents_list(id, discord_id=discord_id, missing=missing, returning=returning)
        print("The response of SeasonsApi->seasons_player_intents_list:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SeasonsApi->seasons_player_intents_list: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| A unique integer value identifying this season. | 
 **discord_id** | **int**|  | [optional] 
 **missing** | **bool**|  | [optional] 
 **returning** | **bool**|  | [optional] 

### Return type

[**List[IntentToPlay]**](IntentToPlay.md)

### Authorization

[Api-Key](../README.md#Api-Key)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**404** |  |  -  |
**4XX** | Client error |  -  |
**5XX** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **seasons_retrieve**
> Season seasons_retrieve(id)

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.season import Season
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
    api_instance = rscapi.SeasonsApi(api_client)
    id = 56 # int | A unique integer value identifying this season.

    try:
        api_response = await api_instance.seasons_retrieve(id)
        print("The response of SeasonsApi->seasons_retrieve:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SeasonsApi->seasons_retrieve: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| A unique integer value identifying this season. | 

### Return type

[**Season**](Season.md)

### Authorization

[Api-Key](../README.md#Api-Key)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**4XX** | Client error |  -  |
**5XX** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **seasons_signup_season_retrieve**
> Season seasons_signup_season_retrieve(league=league)

Get the season currently accepting signups.

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.season import Season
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
    api_instance = rscapi.SeasonsApi(api_client)
    league = 56 # int | League ID. (Default: the default league) (optional)

    try:
        api_response = await api_instance.seasons_signup_season_retrieve(league=league)
        print("The response of SeasonsApi->seasons_signup_season_retrieve:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SeasonsApi->seasons_signup_season_retrieve: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **league** | **int**| League ID. (Default: the default league) | [optional] 

### Return type

[**Season**](Season.md)

### Authorization

[Api-Key](../README.md#Api-Key)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**404** |  |  -  |
**4XX** | Client error |  -  |
**5XX** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **seasons_update**
> Season seasons_update(id, season_write)

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.season import Season
from rscapi.models.season_write import SeasonWrite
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
    api_instance = rscapi.SeasonsApi(api_client)
    id = 56 # int | A unique integer value identifying this season.
    season_write = rscapi.SeasonWrite() # SeasonWrite | 

    try:
        api_response = await api_instance.seasons_update(id, season_write)
        print("The response of SeasonsApi->seasons_update:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SeasonsApi->seasons_update: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| A unique integer value identifying this season. | 
 **season_write** | [**SeasonWrite**](SeasonWrite.md)|  | 

### Return type

[**Season**](Season.md)

### Authorization

[Api-Key](../README.md#Api-Key)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**4XX** | Client error |  -  |
**5XX** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

