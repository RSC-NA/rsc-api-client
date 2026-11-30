# NextSeason


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | [optional] [readonly] 
**number** | **int** |  | [optional] [readonly] 
**signups_open** | **datetime** |  | [optional] [readonly] 

## Example

```python
from rscapi.models.next_season import NextSeason

# TODO update the JSON string below
json = "{}"
# create an instance of NextSeason from a JSON string
next_season_instance = NextSeason.from_json(json)
# print the JSON string representation of the object
print(NextSeason.to_json())

# convert the object into a dict
next_season_dict = next_season_instance.to_dict()
# create an instance of NextSeason from a dict
next_season_from_dict = NextSeason.from_dict(next_season_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


