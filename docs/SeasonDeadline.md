# SeasonDeadline


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**key** | **str** |  | 
**description** | **str** | The rule in relative words | 
**rule** | **str** |  | 
**occurrences** | [**List[DeadlineOccurrence]**](DeadlineOccurrence.md) | Empty for a standing rule | 
**label** | **str** |  | 

## Example

```python
from rscapi.models.season_deadline import SeasonDeadline

# TODO update the JSON string below
json = "{}"
# create an instance of SeasonDeadline from a JSON string
season_deadline_instance = SeasonDeadline.from_json(json)
# print the JSON string representation of the object
print(SeasonDeadline.to_json())

# convert the object into a dict
season_deadline_dict = season_deadline_instance.to_dict()
# create an instance of SeasonDeadline from a dict
season_deadline_from_dict = SeasonDeadline.from_dict(season_deadline_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


