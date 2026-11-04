# ActivityCheckRound

Expects a round from ``ActivityCheckRoundViewSet.queryset``, which annotates the counts.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | [optional] [readonly] 
**season** | **int** | Season ID | [optional] [readonly] 
**kind** | [**KindEnum**](KindEnum.md) |  | [optional] [readonly] 
**opened_at** | **datetime** |  | [optional] [readonly] 
**deadline** | **datetime** |  | [optional] [readonly] 
**late_deadline** | **datetime** |  | [optional] [readonly] 
**accepting** | **bool** | The bot&#39;s activity check command answers this round | [optional] [readonly] 
**settled_at** | **datetime** |  | [optional] [readonly] 
**checked_count** | **int** |  | [optional] [readonly] 
**pending_count** | **int** |  | [optional] [readonly] 
**responded_count** | **int** |  | [optional] [readonly] 
**inactive_count** | **int** |  | [optional] [readonly] 
**late_count** | **int** |  | [optional] [readonly] 
**exempt_count** | **int** |  | [optional] [readonly] 

## Example

```python
from rscapi.models.activity_check_round import ActivityCheckRound

# TODO update the JSON string below
json = "{}"
# create an instance of ActivityCheckRound from a JSON string
activity_check_round_instance = ActivityCheckRound.from_json(json)
# print the JSON string representation of the object
print(ActivityCheckRound.to_json())

# convert the object into a dict
activity_check_round_dict = activity_check_round_instance.to_dict()
# create an instance of ActivityCheckRound from a dict
activity_check_round_from_dict = ActivityCheckRound.from_dict(activity_check_round_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


