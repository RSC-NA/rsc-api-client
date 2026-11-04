# rscapi.IntegrationsApi

All URIs are relative to */api/v1*

Method | HTTP request | Description
------------- | ------------- | -------------
[**integrations_events_list**](IntegrationsApi.md#integrations_events_list) | **GET** /integrations/events/ | 
[**integrations_events_retrieve**](IntegrationsApi.md#integrations_events_retrieve) | **GET** /integrations/events/{id}/ | 


# **integrations_events_list**
> PaginatedLeagueEventListList integrations_events_list(action=action, action__in=action__in, category=category, category__in=category__in, created_at__gte=created_at__gte, created_at__lte=created_at__lte, guild_id=guild_id, id__gt=id__gt, id__gte=id__gte, id__lte=id__lte, include_global=include_global, is_public=is_public, league=league, limit=limit, offset=offset, ordering=ordering, severity=severity, severity__in=severity__in)

List league events, newest first by default. Poll with an id cursor: `?ordering=id&id__gt=<last id seen>`.

**Event ids are allocated before their transaction commits, so a lower id can become visible after a higher
one.** The id comes from a database sequence when the row is inserted, but the row is only readable once the
surrounding transaction commits. A writer that inserted first and committed last leaves a gap that fills in
after you have already read past it.

A consumer that treats the highest id in a page as fully processed will therefore drop the occasional event.
To poll safely:

- Trail the highest id seen by a few minutes rather than advancing the cursor straight to it - long enough to
  cover the slowest writing transaction.
- Keep a short-lived set of ids you have already handled above that watermark, so re-reading the tail does not
  double-process anything.

`created_at` carries the same caveat: it is stamped when the row is inserted, not when it commits, so ordering
or filtering by it does not avoid the gap.


### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.paginated_league_event_list_list import PaginatedLeagueEventListList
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
    api_instance = rscapi.IntegrationsApi(api_client)
    action = 'action_example' # str | Event action code. (optional)
    action__in = 'action__in_example' # str | Comma separated list of action codes, e.g. `WCW,WCL`. (optional)
    category = 'category_example' # str | Event category code. (optional)
    category__in = 'category__in_example' # str | Comma separated list of category codes, e.g. `TRN,ANN`. (optional)
    created_at__gte = '2013-10-20T19:20:30+01:00' # datetime | Events created at or after this datetime (ISO 8601). (optional)
    created_at__lte = '2013-10-20T19:20:30+01:00' # datetime | Events created at or before this datetime (ISO 8601). (optional)
    guild_id = 56 # int | Discord guild ID for league-scoped events. (optional)
    id__gt = 56 # int | Event ID strictly greater than this value. Preferred cursor filter. Ids are allocated before their transaction commits, so a lower id can appear after a higher one - see the endpoint description before advancing a cursor. (optional)
    id__gte = 56 # int | Event ID greater than or equal to this value. (optional)
    id__lte = 56 # int | Event ID less than or equal to this value. (optional)
    include_global = True # bool | Include global events that are not scoped to any league alongside the `guild_id` results. Only has an effect for superusers. (optional)
    is_public = True # bool | Filter events by public visibility. (optional)
    league = 56 # int | League ID. (optional)
    limit = 56 # int | Number of results to return per page. (optional)
    offset = 56 # int | The initial index from which to return the results. (optional)
    ordering = 'ordering_example' # str | Field to order by. Prefix with `-` for descending. One of: `id`, `created_at`. Defaults to newest first. Cursor consumers should use `id` so newly inserted rows append to the end and cannot cross a page boundary. That rules out page-boundary drift, not the pre-commit gap described below - `created_at` is stamped at insert too, so ordering by it does not avoid the gap either. (optional)
    severity = 'severity_example' # str | Event severity code. (optional)
    severity__in = 'severity__in_example' # str | Comma separated list of severity codes, e.g. `ERR,CRT`. (optional)

    try:
        api_response = await api_instance.integrations_events_list(action=action, action__in=action__in, category=category, category__in=category__in, created_at__gte=created_at__gte, created_at__lte=created_at__lte, guild_id=guild_id, id__gt=id__gt, id__gte=id__gte, id__lte=id__lte, include_global=include_global, is_public=is_public, league=league, limit=limit, offset=offset, ordering=ordering, severity=severity, severity__in=severity__in)
        print("The response of IntegrationsApi->integrations_events_list:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling IntegrationsApi->integrations_events_list: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **action** | **str**| Event action code. | [optional] 
 **action__in** | **str**| Comma separated list of action codes, e.g. &#x60;WCW,WCL&#x60;. | [optional] 
 **category** | **str**| Event category code. | [optional] 
 **category__in** | **str**| Comma separated list of category codes, e.g. &#x60;TRN,ANN&#x60;. | [optional] 
 **created_at__gte** | **datetime**| Events created at or after this datetime (ISO 8601). | [optional] 
 **created_at__lte** | **datetime**| Events created at or before this datetime (ISO 8601). | [optional] 
 **guild_id** | **int**| Discord guild ID for league-scoped events. | [optional] 
 **id__gt** | **int**| Event ID strictly greater than this value. Preferred cursor filter. Ids are allocated before their transaction commits, so a lower id can appear after a higher one - see the endpoint description before advancing a cursor. | [optional] 
 **id__gte** | **int**| Event ID greater than or equal to this value. | [optional] 
 **id__lte** | **int**| Event ID less than or equal to this value. | [optional] 
 **include_global** | **bool**| Include global events that are not scoped to any league alongside the &#x60;guild_id&#x60; results. Only has an effect for superusers. | [optional] 
 **is_public** | **bool**| Filter events by public visibility. | [optional] 
 **league** | **int**| League ID. | [optional] 
 **limit** | **int**| Number of results to return per page. | [optional] 
 **offset** | **int**| The initial index from which to return the results. | [optional] 
 **ordering** | **str**| Field to order by. Prefix with &#x60;-&#x60; for descending. One of: &#x60;id&#x60;, &#x60;created_at&#x60;. Defaults to newest first. Cursor consumers should use &#x60;id&#x60; so newly inserted rows append to the end and cannot cross a page boundary. That rules out page-boundary drift, not the pre-commit gap described below - &#x60;created_at&#x60; is stamped at insert too, so ordering by it does not avoid the gap either. | [optional] 
 **severity** | **str**| Event severity code. | [optional] 
 **severity__in** | **str**| Comma separated list of severity codes, e.g. &#x60;ERR,CRT&#x60;. | [optional] 

### Return type

[**PaginatedLeagueEventListList**](PaginatedLeagueEventListList.md)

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

# **integrations_events_retrieve**
> LeagueEventDetail integrations_events_retrieve(id)

### Example

* Api Key Authentication (Api-Key):

```python
import rscapi
from rscapi.models.league_event_detail import LeagueEventDetail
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
    api_instance = rscapi.IntegrationsApi(api_client)
    id = 56 # int | A unique integer value identifying this league event.

    try:
        api_response = await api_instance.integrations_events_retrieve(id)
        print("The response of IntegrationsApi->integrations_events_retrieve:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling IntegrationsApi->integrations_events_retrieve: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| A unique integer value identifying this league event. | 

### Return type

[**LeagueEventDetail**](LeagueEventDetail.md)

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

