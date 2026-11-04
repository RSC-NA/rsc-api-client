# ActivityCheckRoundTier


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**tier_id** | **int** |  | 
**tier_name** | **str** |  | 
**checked_count** | **int** |  | 
**pending_count** | **int** |  | 
**responded_count** | **int** |  | 
**inactive_count** | **int** |  | 
**late_count** | **int** |  | 
**exempt_count** | **int** |  | 
**team_count** | **int** |  | 
**free_agent_count** | **int** | Active free agents now, waivers included | 
**required_free_agents** | **int** |  | 
**under_threshold** | **bool** | Fewer than one free agent per two teams (rule 5.6.10) | 

## Example

```python
from rscapi.models.activity_check_round_tier import ActivityCheckRoundTier

# TODO update the JSON string below
json = "{}"
# create an instance of ActivityCheckRoundTier from a JSON string
activity_check_round_tier_instance = ActivityCheckRoundTier.from_json(json)
# print the JSON string representation of the object
print(ActivityCheckRoundTier.to_json())

# convert the object into a dict
activity_check_round_tier_dict = activity_check_round_tier_instance.to_dict()
# create an instance of ActivityCheckRoundTier from a dict
activity_check_round_tier_from_dict = ActivityCheckRoundTier.from_dict(activity_check_round_tier_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


