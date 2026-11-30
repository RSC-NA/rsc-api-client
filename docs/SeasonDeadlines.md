# SeasonDeadlines


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**season** | [**SeasonRef**](SeasonRef.md) |  | 
**timezone** | **str** | The zone every time is given in | 
**deadlines** | [**List[SeasonDeadline]**](SeasonDeadline.md) |  | 

## Example

```python
from rscapi.models.season_deadlines import SeasonDeadlines

# TODO update the JSON string below
json = "{}"
# create an instance of SeasonDeadlines from a JSON string
season_deadlines_instance = SeasonDeadlines.from_json(json)
# print the JSON string representation of the object
print(SeasonDeadlines.to_json())

# convert the object into a dict
season_deadlines_dict = season_deadlines_instance.to_dict()
# create an instance of SeasonDeadlines from a dict
season_deadlines_from_dict = SeasonDeadlines.from_dict(season_deadlines_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


