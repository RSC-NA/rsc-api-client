# ActivityCheckRoundDetail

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
**tiers** | [**List[ActivityCheckRoundTier]**](ActivityCheckRoundTier.md) | Per-tier report, mid-season rounds only | [optional] [readonly] 

## Example

```python
from rscapi.models.activity_check_round_detail import ActivityCheckRoundDetail

# TODO update the JSON string below
json = "{}"
# create an instance of ActivityCheckRoundDetail from a JSON string
activity_check_round_detail_instance = ActivityCheckRoundDetail.from_json(json)
# print the JSON string representation of the object
print(ActivityCheckRoundDetail.to_json())

# convert the object into a dict
activity_check_round_detail_dict = activity_check_round_detail_instance.to_dict()
# create an instance of ActivityCheckRoundDetail from a dict
activity_check_round_detail_from_dict = ActivityCheckRoundDetail.from_dict(activity_check_round_detail_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


