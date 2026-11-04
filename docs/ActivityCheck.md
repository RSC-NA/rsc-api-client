# ActivityCheck


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**missing** | **bool** | The member has not answered the check | [optional] [readonly] 
**completed** | **bool** | The member has answered the check | [optional] [readonly] 
**season** | **int** | Season ID | [optional] [readonly] 
**member** | **str** |  | 
**rsc_id** | **str** |  | 
**discord_id** | **int** |  | 
**returning_status** | **bool** |  | [optional] 
**round** | **int** | Activity check round ID | [optional] [readonly] 
**kind** | [**KindEnum**](KindEnum.md) |  | [optional] [readonly] 
**state** | [**StateEnum**](StateEnum.md) |  | [optional] 
**responded_at** | **datetime** |  | [optional] 
**deadline** | **datetime** | Mid-season only: answer by this time | [optional] [readonly] 
**late_deadline** | **datetime** | Mid-season only: a later answer stays inactive for the season | [optional] [readonly] 

## Example

```python
from rscapi.models.activity_check import ActivityCheck

# TODO update the JSON string below
json = "{}"
# create an instance of ActivityCheck from a JSON string
activity_check_instance = ActivityCheck.from_json(json)
# print the JSON string representation of the object
print(ActivityCheck.to_json())

# convert the object into a dict
activity_check_dict = activity_check_instance.to_dict()
# create an instance of ActivityCheck from a dict
activity_check_from_dict = ActivityCheck.from_dict(activity_check_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


