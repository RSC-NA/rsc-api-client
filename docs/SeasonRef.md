# SeasonRef


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | [optional] [readonly] 
**number** | **int** |  | [optional] [readonly] 

## Example

```python
from rscapi.models.season_ref import SeasonRef

# TODO update the JSON string below
json = "{}"
# create an instance of SeasonRef from a JSON string
season_ref_instance = SeasonRef.from_json(json)
# print the JSON string representation of the object
print(SeasonRef.to_json())

# convert the object into a dict
season_ref_dict = season_ref_instance.to_dict()
# create an instance of SeasonRef from a dict
season_ref_from_dict = SeasonRef.from_dict(season_ref_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


