# rscapi.MembersApi

All URIs are relative to */api/v1*

Method | HTTP request | Description
------------- | ------------- | -------------
[**members_accounts_retrieve**](MembersApi.md#members_accounts_retrieve) | **GET** /members/{id}/accounts/ | 
[**members_activity_check_create**](MembersApi.md#members_activity_check_create) | **POST** /members/{id}/activity_check/ | 
[**members_ban_create**](MembersApi.md#members_ban_create) | **POST** /members/{id}/ban/ | 
[**members_bans_list**](MembersApi.md#members_bans_list) | **GET** /members/{id}/bans/ | 
[**members_contract_status_retrieve**](MembersApi.md#members_contract_status_retrieve) | **GET** /members/{id}/contract_status/ | 
[**members_create**](MembersApi.md#members_create) | **POST** /members/ | 
[**members_destroy**](MembersApi.md#members_destroy) | **DELETE** /members/{id}/ | 
[**members_elevated_roles_create**](MembersApi.md#members_elevated_roles_create) | **POST** /members/{member_id}/elevated_roles/ | 
[**members_elevated_roles_destroy**](MembersApi.md#members_elevated_roles_destroy) | **DELETE** /members/{member_id}/elevated_roles/{id}/ | 
[**members_elevated_roles_list**](MembersApi.md#members_elevated_roles_list) | **GET** /members/{member_id}/elevated_roles/ | 
[**members_elevated_roles_partial_update**](MembersApi.md#members_elevated_roles_partial_update) | **PATCH** /members/{member_id}/elevated_roles/{id}/ | 
[**members_elevated_roles_retrieve**](MembersApi.md#members_elevated_roles_retrieve) | **GET** /members/{member_id}/elevated_roles/{id}/ | 
[**members_elevated_roles_update**](MembersApi.md#members_elevated_roles_update) | **PUT** /members/{member_id}/elevated_roles/{id}/ | 
[**members_intent_to_play_create**](MembersApi.md#members_intent_to_play_create) | **POST** /members/{id}/intent_to_play/ | 
[**members_list**](MembersApi.md#members_list) | **GET** /members/ | 
[**members_make_player_create**](MembersApi.md#members_make_player_create) | **POST** /members/{id}/make_player/ | 
[**members_member_league_drop_create**](MembersApi.md#members_member_league_drop_create) | **POST** /members/{id}/member_league_drop/ | 
[**members_name_change_partial_update**](MembersApi.md#members_name_change_partial_update) | **PATCH** /members/{id}/name_change/ | 
[**members_name_changes_list**](MembersApi.md#members_name_changes_list) | **GET** /members/{id}/name_changes/ | 
[**members_partial_update**](MembersApi.md#members_partial_update) | **PATCH** /members/{id}/ | 
[**members_permfa_signup_create**](MembersApi.md#members_permfa_signup_create) | **POST** /members/{id}/permfa_signup/ | 
[**members_postseason_stats_retrieve**](MembersApi.md#members_postseason_stats_retrieve) | **GET** /members/{id}/postseason_stats/ | 
[**members_retrieve**](MembersApi.md#members_retrieve) | **GET** /members/{id}/ | 
[**members_signup_create**](MembersApi.md#members_signup_create) | **POST** /members/{id}/signup/ | 
[**members_stats_retrieve**](MembersApi.md#members_stats_retrieve) | **GET** /members/{id}/stats/ | 
[**members_transfer_account_create**](MembersApi.md#members_transfer_account_create) | **POST** /members/{id}/transfer_account/ | 
[**members_unban_create**](MembersApi.md#members_unban_create) | **POST** /members/{id}/unban/ | 
[**members_update**](MembersApi.md#members_update) | **PUT** /members/{id}/ | 
[**members_update_discord_id_create**](MembersApi.md#members_update_discord_id_create) | **POST** /members/{id}/update_discord_id/ | 


# **members_accounts_retrieve**
> MemberTracker members_accounts_retrieve(id)

Get accounts for a user

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.member_tracker import MemberTracker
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
    api_instance = rscapi.MembersApi(api_client)
    id = 56 # int | A unique integer value identifying this user.

    try:
        api_response = await api_instance.members_accounts_retrieve(id)
        print("The response of MembersApi->members_accounts_retrieve:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MembersApi->members_accounts_retrieve: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| A unique integer value identifying this user. | 

### Return type

[**MemberTracker**](MemberTracker.md)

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

# **members_activity_check_create**
> ActivityCheck members_activity_check_create(id, activity_request)

Apply this mixin to any view or viewset to get multiple field filtering
based on a `lookup_fields` attribute, instead of the default single field filtering.

The primary key is tried first, then each alternate field in turn. A field is skipped
when the URL value is not something that column can hold (e.g. a non-numeric string
against an integer column), so a bad lookup value is a 404 rather than a 500.

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.activity_check import ActivityCheck
from rscapi.models.activity_request import ActivityRequest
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
    api_instance = rscapi.MembersApi(api_client)
    id = 56 # int | A unique integer value identifying this user.
    activity_request = rscapi.ActivityRequest() # ActivityRequest | 

    try:
        api_response = await api_instance.members_activity_check_create(id, activity_request)
        print("The response of MembersApi->members_activity_check_create:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MembersApi->members_activity_check_create: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| A unique integer value identifying this user. | 
 **activity_request** | [**ActivityRequest**](ActivityRequest.md)|  | 

### Return type

[**ActivityCheck**](ActivityCheck.md)

### Authorization

[Api-Key](../README.md#Api-Key)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**202** |  |  -  |
**404** |  |  -  |
**403** |  |  -  |
**400** |  |  -  |
**4XX** | Client error |  -  |
**5XX** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **members_ban_create**
> MemberBanResult members_ban_create(id, member_ban_request)

Ban a member. A league ban flips their current and upcoming league player rows to Banned and releases any row on a team from its roster. The response lists the BAN transactions those releases recorded.

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.member_ban_request import MemberBanRequest
from rscapi.models.member_ban_result import MemberBanResult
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
    api_instance = rscapi.MembersApi(api_client)
    id = 56 # int | A unique integer value identifying this user.
    member_ban_request = rscapi.MemberBanRequest() # MemberBanRequest | 

    try:
        api_response = await api_instance.members_ban_create(id, member_ban_request)
        print("The response of MembersApi->members_ban_create:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MembersApi->members_ban_create: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| A unique integer value identifying this user. | 
 **member_ban_request** | [**MemberBanRequest**](MemberBanRequest.md)|  | 

### Return type

[**MemberBanResult**](MemberBanResult.md)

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

# **members_bans_list**
> List[MemberBan] members_bans_list(id, kind=kind)

The member's ban history, newest first. Admins only: the notes are moderation detail.

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.member_ban import MemberBan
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
    api_instance = rscapi.MembersApi(api_client)
    id = 56 # int | A unique integer value identifying this user.
    kind = 'kind_example' # str | * `LG` - League (optional)

    try:
        api_response = await api_instance.members_bans_list(id, kind=kind)
        print("The response of MembersApi->members_bans_list:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MembersApi->members_bans_list: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| A unique integer value identifying this user. | 
 **kind** | **str**| * &#x60;LG&#x60; - League | [optional] 

### Return type

[**List[MemberBan]**](MemberBan.md)

### Authorization

[Api-Key](../README.md#Api-Key)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**403** |  |  -  |
**404** |  |  -  |
**4XX** | Client error |  -  |
**5XX** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **members_contract_status_retrieve**
> LeaguePlayer members_contract_status_retrieve(id, league=league, season=season, season_number=season_number)

GET /member/{id}/contract_status/

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.league_player import LeaguePlayer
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
    api_instance = rscapi.MembersApi(api_client)
    id = 56 # int | A unique integer value identifying this user.
    league = 56 # int | League ID. (Default: the default league) (optional)
    season = 56 # int | Season ID, within the league. (Default: the league's current season) (optional)
    season_number = 56 # int | Season number, within the league. Ignored when `season` is given. (optional)

    try:
        api_response = await api_instance.members_contract_status_retrieve(id, league=league, season=season, season_number=season_number)
        print("The response of MembersApi->members_contract_status_retrieve:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MembersApi->members_contract_status_retrieve: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| A unique integer value identifying this user. | 
 **league** | **int**| League ID. (Default: the default league) | [optional] 
 **season** | **int**| Season ID, within the league. (Default: the league&#39;s current season) | [optional] 
 **season_number** | **int**| Season number, within the league. Ignored when &#x60;season&#x60; is given. | [optional] 

### Return type

[**LeaguePlayer**](LeaguePlayer.md)

### Authorization

[Api-Key](../README.md#Api-Key)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**400** |  |  -  |
**404** |  |  -  |
**4XX** | Client error |  -  |
**5XX** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **members_create**
> Member members_create(create_member_input)

Create a new member.

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.create_member_input import CreateMemberInput
from rscapi.models.member import Member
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
    api_instance = rscapi.MembersApi(api_client)
    create_member_input = rscapi.CreateMemberInput() # CreateMemberInput | 

    try:
        api_response = await api_instance.members_create(create_member_input)
        print("The response of MembersApi->members_create:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MembersApi->members_create: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_member_input** | [**CreateMemberInput**](CreateMemberInput.md)|  | 

### Return type

[**Member**](Member.md)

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
**4XX** | Client error |  -  |
**5XX** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **members_destroy**
> members_destroy(id)

Delete a member record that holds no history: a duplicate or mistaken account.

Superusers only: a member belongs to no single league, so a league admin's role
could not scope it. A member with league, stats or MMR history is refused; the
delete would cascade it away (or hit a PROTECT and 500, as it used to).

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
    api_instance = rscapi.MembersApi(api_client)
    id = 56 # int | A unique integer value identifying this user.

    try:
        await api_instance.members_destroy(id)
    except Exception as e:
        print("Exception when calling MembersApi->members_destroy: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| A unique integer value identifying this user. | 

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
**403** |  |  -  |
**409** |  |  -  |
**4XX** | Client error |  -  |
**5XX** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **members_elevated_roles_create**
> Member members_elevated_roles_create(member_id, elevated_role_input)

Create a new elevated role for member.

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.elevated_role_input import ElevatedRoleInput
from rscapi.models.member import Member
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
    api_instance = rscapi.MembersApi(api_client)
    member_id = 56 # int | Member database ID or Discord ID.
    elevated_role_input = rscapi.ElevatedRoleInput() # ElevatedRoleInput | 

    try:
        api_response = await api_instance.members_elevated_roles_create(member_id, elevated_role_input)
        print("The response of MembersApi->members_elevated_roles_create:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MembersApi->members_elevated_roles_create: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **member_id** | **int**| Member database ID or Discord ID. | 
 **elevated_role_input** | [**ElevatedRoleInput**](ElevatedRoleInput.md)|  | 

### Return type

[**Member**](Member.md)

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
**4XX** | Client error |  -  |
**5XX** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **members_elevated_roles_destroy**
> members_elevated_roles_destroy(id, member_id)

Delete an elevated role by its ID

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
    api_instance = rscapi.MembersApi(api_client)
    id = 56 # int | A unique integer value identifying this elevated role.
    member_id = 56 # int | Member database ID or Discord ID.

    try:
        await api_instance.members_elevated_roles_destroy(id, member_id)
    except Exception as e:
        print("Exception when calling MembersApi->members_elevated_roles_destroy: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| A unique integer value identifying this elevated role. | 
 **member_id** | **int**| Member database ID or Discord ID. | 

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
**404** |  |  -  |
**403** |  |  -  |
**4XX** | Client error |  -  |
**5XX** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **members_elevated_roles_list**
> List[ElevatedRole] members_elevated_roles_list(member_id, league=league, position=position)

List elevated roles for a member.

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.elevated_role import ElevatedRole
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
    api_instance = rscapi.MembersApi(api_client)
    member_id = 56 # int | Member database ID or Discord ID.
    league = 56 # int | League ID (optional)
    position = 'position_example' # str | Staff position (optional)

    try:
        api_response = await api_instance.members_elevated_roles_list(member_id, league=league, position=position)
        print("The response of MembersApi->members_elevated_roles_list:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MembersApi->members_elevated_roles_list: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **member_id** | **int**| Member database ID or Discord ID. | 
 **league** | **int**| League ID | [optional] 
 **position** | **str**| Staff position | [optional] 

### Return type

[**List[ElevatedRole]**](ElevatedRole.md)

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

# **members_elevated_roles_partial_update**
> ElevatedRole members_elevated_roles_partial_update(id, member_id, patched_elevated_role_update=patched_elevated_role_update)

Update part of an elevated role. Unlike PUT, omitted fields keep their current values. Same permission and sync-ownership rules as PUT.

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.elevated_role import ElevatedRole
from rscapi.models.patched_elevated_role_update import PatchedElevatedRoleUpdate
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
    api_instance = rscapi.MembersApi(api_client)
    id = 56 # int | A unique integer value identifying this elevated role.
    member_id = 56 # int | Member database ID or Discord ID.
    patched_elevated_role_update = rscapi.PatchedElevatedRoleUpdate() # PatchedElevatedRoleUpdate |  (optional)

    try:
        api_response = await api_instance.members_elevated_roles_partial_update(id, member_id, patched_elevated_role_update=patched_elevated_role_update)
        print("The response of MembersApi->members_elevated_roles_partial_update:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MembersApi->members_elevated_roles_partial_update: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| A unique integer value identifying this elevated role. | 
 **member_id** | **int**| Member database ID or Discord ID. | 
 **patched_elevated_role_update** | [**PatchedElevatedRoleUpdate**](PatchedElevatedRoleUpdate.md)|  | [optional] 

### Return type

[**ElevatedRole**](ElevatedRole.md)

### Authorization

[Api-Key](../README.md#Api-Key)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**400** |  |  -  |
**403** |  |  -  |
**404** |  |  -  |
**4XX** | Client error |  -  |
**5XX** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **members_elevated_roles_retrieve**
> ElevatedRole members_elevated_roles_retrieve(id, member_id)

Apply this mixin to any view or viewset to get multiple field filtering
based on a `lookup_fields` attribute, instead of the default single field filtering.

The primary key is tried first, then each alternate field in turn. A field is skipped
when the URL value is not something that column can hold (e.g. a non-numeric string
against an integer column), so a bad lookup value is a 404 rather than a 500.

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.elevated_role import ElevatedRole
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
    api_instance = rscapi.MembersApi(api_client)
    id = 56 # int | A unique integer value identifying this elevated role.
    member_id = 56 # int | Member database ID or Discord ID.

    try:
        api_response = await api_instance.members_elevated_roles_retrieve(id, member_id)
        print("The response of MembersApi->members_elevated_roles_retrieve:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MembersApi->members_elevated_roles_retrieve: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| A unique integer value identifying this elevated role. | 
 **member_id** | **int**| Member database ID or Discord ID. | 

### Return type

[**ElevatedRole**](ElevatedRole.md)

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

# **members_elevated_roles_update**
> ElevatedRole members_elevated_roles_update(id, member_id, elevated_role_update)

Replace an elevated role. This is a full replace: omitted `position`, `gm`, `agm` and `franchise` are reset to their defaults -- use PATCH to change a single field.

`member` and `league` are fixed. Moving a grant to another league means deleting this role and creating a new one there.

The executor must hold Admin in this role's league. A successful edit marks the row as manually sourced, so the Discord sync stops reclaiming it.

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.elevated_role import ElevatedRole
from rscapi.models.elevated_role_update import ElevatedRoleUpdate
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
    api_instance = rscapi.MembersApi(api_client)
    id = 56 # int | A unique integer value identifying this elevated role.
    member_id = 56 # int | Member database ID or Discord ID.
    elevated_role_update = rscapi.ElevatedRoleUpdate() # ElevatedRoleUpdate | 

    try:
        api_response = await api_instance.members_elevated_roles_update(id, member_id, elevated_role_update)
        print("The response of MembersApi->members_elevated_roles_update:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MembersApi->members_elevated_roles_update: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| A unique integer value identifying this elevated role. | 
 **member_id** | **int**| Member database ID or Discord ID. | 
 **elevated_role_update** | [**ElevatedRoleUpdate**](ElevatedRoleUpdate.md)|  | 

### Return type

[**ElevatedRole**](ElevatedRole.md)

### Authorization

[Api-Key](../README.md#Api-Key)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**400** |  |  -  |
**403** |  |  -  |
**404** |  |  -  |
**4XX** | Client error |  -  |
**5XX** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **members_intent_to_play_create**
> Deleted members_intent_to_play_create(id, intent_to_play_request)

Intent to play endpoint for returning players. A 201 carries the LeaguePlayer (created pre-season, or the existing one when intent is recorded mid-season); a 200 carries a Deleted payload for pre-season acknowledgments and withdrawals.

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.deleted import Deleted
from rscapi.models.intent_to_play_request import IntentToPlayRequest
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
    api_instance = rscapi.MembersApi(api_client)
    id = 56 # int | A unique integer value identifying this user.
    intent_to_play_request = rscapi.IntentToPlayRequest() # IntentToPlayRequest | 

    try:
        api_response = await api_instance.members_intent_to_play_create(id, intent_to_play_request)
        print("The response of MembersApi->members_intent_to_play_create:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MembersApi->members_intent_to_play_create: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| A unique integer value identifying this user. | 
 **intent_to_play_request** | [**IntentToPlayRequest**](IntentToPlayRequest.md)|  | 

### Return type

[**Deleted**](Deleted.md)

### Authorization

[Api-Key](../README.md#Api-Key)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**201** |  |  -  |
**403** |  |  -  |
**404** |  |  -  |
**405** |  |  -  |
**409** |  |  -  |
**4XX** | Client error |  -  |
**5XX** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **members_list**
> PaginatedMemberList members_list(discord_id=discord_id, discord_username=discord_username, limit=limit, offset=offset, rsc_name=rsc_name)

Apply this mixin to any view or viewset to get multiple field filtering
based on a `lookup_fields` attribute, instead of the default single field filtering.

The primary key is tried first, then each alternate field in turn. A field is skipped
when the URL value is not something that column can hold (e.g. a non-numeric string
against an integer column), so a bad lookup value is a 404 rather than a 500.

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.paginated_member_list import PaginatedMemberList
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
    api_instance = rscapi.MembersApi(api_client)
    discord_id = 56 # int | Discord ID of member to search for (optional)
    discord_username = 'discord_username_example' # str | Discord Username Contains (optional)
    limit = 56 # int | Number of results to return per page. (optional)
    offset = 56 # int | The initial index from which to return the results. (optional)
    rsc_name = 'rsc_name_example' # str | RSC Username Contains (optional)

    try:
        api_response = await api_instance.members_list(discord_id=discord_id, discord_username=discord_username, limit=limit, offset=offset, rsc_name=rsc_name)
        print("The response of MembersApi->members_list:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MembersApi->members_list: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **discord_id** | **int**| Discord ID of member to search for | [optional] 
 **discord_username** | **str**| Discord Username Contains | [optional] 
 **limit** | **int**| Number of results to return per page. | [optional] 
 **offset** | **int**| The initial index from which to return the results. | [optional] 
 **rsc_name** | **str**| RSC Username Contains | [optional] 

### Return type

[**PaginatedMemberList**](PaginatedMemberList.md)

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

# **members_make_player_create**
> LeaguePlayer members_make_player_create(id, league_player_signup)

Make a player a league player. Refused for a member under a league ban.

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.league_player import LeaguePlayer
from rscapi.models.league_player_signup import LeaguePlayerSignup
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
    api_instance = rscapi.MembersApi(api_client)
    id = 56 # int | A unique integer value identifying this user.
    league_player_signup = rscapi.LeaguePlayerSignup() # LeaguePlayerSignup | 

    try:
        api_response = await api_instance.members_make_player_create(id, league_player_signup)
        print("The response of MembersApi->members_make_player_create:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MembersApi->members_make_player_create: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| A unique integer value identifying this user. | 
 **league_player_signup** | [**LeaguePlayerSignup**](LeaguePlayerSignup.md)|  | 

### Return type

[**LeaguePlayer**](LeaguePlayer.md)

### Authorization

[Api-Key](../README.md#Api-Key)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** |  |  -  |
**403** |  |  -  |
**4XX** | Client error |  -  |
**5XX** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **members_member_league_drop_create**
> Member members_member_league_drop_create(id, member_league_drop_request)

Apply this mixin to any view or viewset to get multiple field filtering
based on a `lookup_fields` attribute, instead of the default single field filtering.

The primary key is tried first, then each alternate field in turn. A field is skipped
when the URL value is not something that column can hold (e.g. a non-numeric string
against an integer column), so a bad lookup value is a 404 rather than a 500.

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.member import Member
from rscapi.models.member_league_drop_request import MemberLeagueDropRequest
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
    api_instance = rscapi.MembersApi(api_client)
    id = 56 # int | A unique integer value identifying this user.
    member_league_drop_request = rscapi.MemberLeagueDropRequest() # MemberLeagueDropRequest | 

    try:
        api_response = await api_instance.members_member_league_drop_create(id, member_league_drop_request)
        print("The response of MembersApi->members_member_league_drop_create:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MembersApi->members_member_league_drop_create: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| A unique integer value identifying this user. | 
 **member_league_drop_request** | [**MemberLeagueDropRequest**](MemberLeagueDropRequest.md)|  | 

### Return type

[**Member**](Member.md)

### Authorization

[Api-Key](../README.md#Api-Key)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**202** |  |  -  |
**404** |  |  -  |
**400** |  |  -  |
**4XX** | Client error |  -  |
**5XX** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **members_name_change_partial_update**
> Member members_name_change_partial_update(id, patched_member_name_change_request=patched_member_name_change_request)

Apply this mixin to any view or viewset to get multiple field filtering
based on a `lookup_fields` attribute, instead of the default single field filtering.

The primary key is tried first, then each alternate field in turn. A field is skipped
when the URL value is not something that column can hold (e.g. a non-numeric string
against an integer column), so a bad lookup value is a 404 rather than a 500.

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.member import Member
from rscapi.models.patched_member_name_change_request import PatchedMemberNameChangeRequest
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
    api_instance = rscapi.MembersApi(api_client)
    id = 56 # int | A unique integer value identifying this user.
    patched_member_name_change_request = rscapi.PatchedMemberNameChangeRequest() # PatchedMemberNameChangeRequest |  (optional)

    try:
        api_response = await api_instance.members_name_change_partial_update(id, patched_member_name_change_request=patched_member_name_change_request)
        print("The response of MembersApi->members_name_change_partial_update:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MembersApi->members_name_change_partial_update: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| A unique integer value identifying this user. | 
 **patched_member_name_change_request** | [**PatchedMemberNameChangeRequest**](PatchedMemberNameChangeRequest.md)|  | [optional] 

### Return type

[**Member**](Member.md)

### Authorization

[Api-Key](../README.md#Api-Key)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**202** |  |  -  |
**400** |  |  -  |
**403** |  |  -  |
**404** |  |  -  |
**4XX** | Client error |  -  |
**5XX** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **members_name_changes_list**
> PaginatedNameChangeHistoryList members_name_changes_list(id, discord_id=discord_id, discord_username=discord_username, limit=limit, offset=offset, rsc_name=rsc_name)

Apply this mixin to any view or viewset to get multiple field filtering
based on a `lookup_fields` attribute, instead of the default single field filtering.

The primary key is tried first, then each alternate field in turn. A field is skipped
when the URL value is not something that column can hold (e.g. a non-numeric string
against an integer column), so a bad lookup value is a 404 rather than a 500.

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.paginated_name_change_history_list import PaginatedNameChangeHistoryList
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
    api_instance = rscapi.MembersApi(api_client)
    id = 56 # int | A unique integer value identifying this user.
    discord_id = 56 # int | Discord ID. (optional)
    discord_username = 'discord_username_example' # str | Discord Username Contains (optional)
    limit = 56 # int | Number of results to return per page. (optional)
    offset = 56 # int | The initial index from which to return the results. (optional)
    rsc_name = 'rsc_name_example' # str | RSC Username Contains (optional)

    try:
        api_response = await api_instance.members_name_changes_list(id, discord_id=discord_id, discord_username=discord_username, limit=limit, offset=offset, rsc_name=rsc_name)
        print("The response of MembersApi->members_name_changes_list:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MembersApi->members_name_changes_list: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| A unique integer value identifying this user. | 
 **discord_id** | **int**| Discord ID. | [optional] 
 **discord_username** | **str**| Discord Username Contains | [optional] 
 **limit** | **int**| Number of results to return per page. | [optional] 
 **offset** | **int**| The initial index from which to return the results. | [optional] 
 **rsc_name** | **str**| RSC Username Contains | [optional] 

### Return type

[**PaginatedNameChangeHistoryList**](PaginatedNameChangeHistoryList.md)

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

# **members_partial_update**
> Member members_partial_update(id, patched_member_update=patched_member_update)

Apply this mixin to any view or viewset to get multiple field filtering
based on a `lookup_fields` attribute, instead of the default single field filtering.

The primary key is tried first, then each alternate field in turn. A field is skipped
when the URL value is not something that column can hold (e.g. a non-numeric string
against an integer column), so a bad lookup value is a 404 rather than a 500.

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.member import Member
from rscapi.models.patched_member_update import PatchedMemberUpdate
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
    api_instance = rscapi.MembersApi(api_client)
    id = 56 # int | A unique integer value identifying this user.
    patched_member_update = rscapi.PatchedMemberUpdate() # PatchedMemberUpdate |  (optional)

    try:
        api_response = await api_instance.members_partial_update(id, patched_member_update=patched_member_update)
        print("The response of MembersApi->members_partial_update:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MembersApi->members_partial_update: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| A unique integer value identifying this user. | 
 **patched_member_update** | [**PatchedMemberUpdate**](PatchedMemberUpdate.md)|  | [optional] 

### Return type

[**Member**](Member.md)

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

# **members_permfa_signup_create**
> LeaguePlayer members_permfa_signup_create(id, perm_fa_signup_details)

PermFA signup endpoint

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.league_player import LeaguePlayer
from rscapi.models.perm_fa_signup_details import PermFASignupDetails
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
    api_instance = rscapi.MembersApi(api_client)
    id = 56 # int | A unique integer value identifying this user.
    perm_fa_signup_details = rscapi.PermFASignupDetails() # PermFASignupDetails | 

    try:
        api_response = await api_instance.members_permfa_signup_create(id, perm_fa_signup_details)
        print("The response of MembersApi->members_permfa_signup_create:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MembersApi->members_permfa_signup_create: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| A unique integer value identifying this user. | 
 **perm_fa_signup_details** | [**PermFASignupDetails**](PermFASignupDetails.md)|  | 

### Return type

[**LeaguePlayer**](LeaguePlayer.md)

### Authorization

[Api-Key](../README.md#Api-Key)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**202** |  |  -  |
**400** |  |  -  |
**403** |  |  -  |
**405** |  |  -  |
**409** |  |  -  |
**4XX** | Client error |  -  |
**5XX** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **members_postseason_stats_retrieve**
> PlayerSeasonStats members_postseason_stats_retrieve(id, league=league, season=season, season_number=season_number)

Get postseason stats for a player. Prefer `stats/?stats_type=PST`.

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.player_season_stats import PlayerSeasonStats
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
    api_instance = rscapi.MembersApi(api_client)
    id = 56 # int | A unique integer value identifying this user.
    league = 56 # int | League ID. (Default: the default league) (optional)
    season = 56 # int | Season ID, within the league. (Default: the league's current season) (optional)
    season_number = 56 # int | Season number, within the league. Ignored when `season` is given. (optional)

    try:
        api_response = await api_instance.members_postseason_stats_retrieve(id, league=league, season=season, season_number=season_number)
        print("The response of MembersApi->members_postseason_stats_retrieve:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MembersApi->members_postseason_stats_retrieve: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| A unique integer value identifying this user. | 
 **league** | **int**| League ID. (Default: the default league) | [optional] 
 **season** | **int**| Season ID, within the league. (Default: the league&#39;s current season) | [optional] 
 **season_number** | **int**| Season number, within the league. Ignored when &#x60;season&#x60; is given. | [optional] 

### Return type

[**PlayerSeasonStats**](PlayerSeasonStats.md)

### Authorization

[Api-Key](../README.md#Api-Key)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**400** |  |  -  |
**404** |  |  -  |
**4XX** | Client error |  -  |
**5XX** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **members_retrieve**
> Member members_retrieve(id)

Apply this mixin to any view or viewset to get multiple field filtering
based on a `lookup_fields` attribute, instead of the default single field filtering.

The primary key is tried first, then each alternate field in turn. A field is skipped
when the URL value is not something that column can hold (e.g. a non-numeric string
against an integer column), so a bad lookup value is a 404 rather than a 500.

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.member import Member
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
    api_instance = rscapi.MembersApi(api_client)
    id = 56 # int | A unique integer value identifying this user.

    try:
        api_response = await api_instance.members_retrieve(id)
        print("The response of MembersApi->members_retrieve:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MembersApi->members_retrieve: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| A unique integer value identifying this user. | 

### Return type

[**Member**](Member.md)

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

# **members_signup_create**
> LeaguePlayer members_signup_create(id, signup_details_request)

Member signup endpoint so a player can play.

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.league_player import LeaguePlayer
from rscapi.models.signup_details_request import SignupDetailsRequest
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
    api_instance = rscapi.MembersApi(api_client)
    id = 56 # int | A unique integer value identifying this user.
    signup_details_request = rscapi.SignupDetailsRequest() # SignupDetailsRequest | 

    try:
        api_response = await api_instance.members_signup_create(id, signup_details_request)
        print("The response of MembersApi->members_signup_create:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MembersApi->members_signup_create: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| A unique integer value identifying this user. | 
 **signup_details_request** | [**SignupDetailsRequest**](SignupDetailsRequest.md)|  | 

### Return type

[**LeaguePlayer**](LeaguePlayer.md)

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
**405** |  |  -  |
**409** |  |  -  |
**4XX** | Client error |  -  |
**5XX** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **members_stats_retrieve**
> PlayerSeasonStats members_stats_retrieve(id, league=league, season=season, season_number=season_number, stats_type=stats_type)

Get stats for a player. Defaults to regular season; pass `stats_type=PRE` or `stats_type=PST` for the preseason/postseason buckets. The buckets are never combined.

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.player_season_stats import PlayerSeasonStats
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
    api_instance = rscapi.MembersApi(api_client)
    id = 56 # int | A unique integer value identifying this user.
    league = 56 # int | League ID. (Default: the default league) (optional)
    season = 56 # int | Season ID, within the league. (Default: the league's current season) (optional)
    season_number = 56 # int | Season number, within the league. Ignored when `season` is given. (optional)
    stats_type = 'REG' # str | Which stats bucket to return: REG (regular season, the default), PRE (preseason), PST (postseason). Buckets are stored and returned separately, never combined. (optional) (default to 'REG')

    try:
        api_response = await api_instance.members_stats_retrieve(id, league=league, season=season, season_number=season_number, stats_type=stats_type)
        print("The response of MembersApi->members_stats_retrieve:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MembersApi->members_stats_retrieve: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| A unique integer value identifying this user. | 
 **league** | **int**| League ID. (Default: the default league) | [optional] 
 **season** | **int**| Season ID, within the league. (Default: the league&#39;s current season) | [optional] 
 **season_number** | **int**| Season number, within the league. Ignored when &#x60;season&#x60; is given. | [optional] 
 **stats_type** | **str**| Which stats bucket to return: REG (regular season, the default), PRE (preseason), PST (postseason). Buckets are stored and returned separately, never combined. | [optional] [default to &#39;REG&#39;]

### Return type

[**PlayerSeasonStats**](PlayerSeasonStats.md)

### Authorization

[Api-Key](../README.md#Api-Key)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**400** |  |  -  |
**404** |  |  -  |
**4XX** | Client error |  -  |
**5XX** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **members_transfer_account_create**
> Member members_transfer_account_create(id, member_transfer_request)

Apply this mixin to any view or viewset to get multiple field filtering
based on a `lookup_fields` attribute, instead of the default single field filtering.

The primary key is tried first, then each alternate field in turn. A field is skipped
when the URL value is not something that column can hold (e.g. a non-numeric string
against an integer column), so a bad lookup value is a 404 rather than a 500.

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.member import Member
from rscapi.models.member_transfer_request import MemberTransferRequest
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
    api_instance = rscapi.MembersApi(api_client)
    id = 56 # int | A unique integer value identifying this user.
    member_transfer_request = rscapi.MemberTransferRequest() # MemberTransferRequest | 

    try:
        api_response = await api_instance.members_transfer_account_create(id, member_transfer_request)
        print("The response of MembersApi->members_transfer_account_create:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MembersApi->members_transfer_account_create: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| A unique integer value identifying this user. | 
 **member_transfer_request** | [**MemberTransferRequest**](MemberTransferRequest.md)|  | 

### Return type

[**Member**](Member.md)

### Authorization

[Api-Key](../README.md#Api-Key)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**202** |  |  -  |
**400** |  |  -  |
**4XX** | Client error |  -  |
**5XX** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **members_unban_create**
> MemberBan members_unban_create(id, member_unban_request)

Lift the member's active ban of a kind. To change a ban, unban and then ban again.

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.member_ban import MemberBan
from rscapi.models.member_unban_request import MemberUnbanRequest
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
    api_instance = rscapi.MembersApi(api_client)
    id = 56 # int | A unique integer value identifying this user.
    member_unban_request = rscapi.MemberUnbanRequest() # MemberUnbanRequest | 

    try:
        api_response = await api_instance.members_unban_create(id, member_unban_request)
        print("The response of MembersApi->members_unban_create:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MembersApi->members_unban_create: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| A unique integer value identifying this user. | 
 **member_unban_request** | [**MemberUnbanRequest**](MemberUnbanRequest.md)|  | 

### Return type

[**MemberBan**](MemberBan.md)

### Authorization

[Api-Key](../README.md#Api-Key)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**400** |  |  -  |
**403** |  |  -  |
**404** |  |  -  |
**409** |  |  -  |
**4XX** | Client error |  -  |
**5XX** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **members_update**
> Member members_update(id, member_update)

Apply this mixin to any view or viewset to get multiple field filtering
based on a `lookup_fields` attribute, instead of the default single field filtering.

The primary key is tried first, then each alternate field in turn. A field is skipped
when the URL value is not something that column can hold (e.g. a non-numeric string
against an integer column), so a bad lookup value is a 404 rather than a 500.

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.member import Member
from rscapi.models.member_update import MemberUpdate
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
    api_instance = rscapi.MembersApi(api_client)
    id = 56 # int | A unique integer value identifying this user.
    member_update = rscapi.MemberUpdate() # MemberUpdate | 

    try:
        api_response = await api_instance.members_update(id, member_update)
        print("The response of MembersApi->members_update:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MembersApi->members_update: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| A unique integer value identifying this user. | 
 **member_update** | [**MemberUpdate**](MemberUpdate.md)|  | 

### Return type

[**Member**](Member.md)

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

# **members_update_discord_id_create**
> Member members_update_discord_id_create(id, member_transfer_request)

Apply this mixin to any view or viewset to get multiple field filtering
based on a `lookup_fields` attribute, instead of the default single field filtering.

The primary key is tried first, then each alternate field in turn. A field is skipped
when the URL value is not something that column can hold (e.g. a non-numeric string
against an integer column), so a bad lookup value is a 404 rather than a 500.

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.member import Member
from rscapi.models.member_transfer_request import MemberTransferRequest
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
    api_instance = rscapi.MembersApi(api_client)
    id = 56 # int | A unique integer value identifying this user.
    member_transfer_request = rscapi.MemberTransferRequest() # MemberTransferRequest | 

    try:
        api_response = await api_instance.members_update_discord_id_create(id, member_transfer_request)
        print("The response of MembersApi->members_update_discord_id_create:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MembersApi->members_update_discord_id_create: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| A unique integer value identifying this user. | 
 **member_transfer_request** | [**MemberTransferRequest**](MemberTransferRequest.md)|  | 

### Return type

[**Member**](Member.md)

### Authorization

[Api-Key](../README.md#Api-Key)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**202** |  |  -  |
**400** |  |  -  |
**4XX** | Client error |  -  |
**5XX** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

