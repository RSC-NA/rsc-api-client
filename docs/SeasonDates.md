# SeasonDates


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**season** | [**SeasonRef**](SeasonRef.md) |  | 
**timezone** | **str** | The zone every time is given in | 
**dates** | [**List[SeasonDate]**](SeasonDate.md) | By phase, then time, with unknown times last | 
**days_off_known** | **bool** | False until the regular season schedule is imported | 
**next_season** | [**NextSeason**](NextSeason.md) |  | 

## Example

```python
from rscapi.models.season_dates import SeasonDates

# TODO update the JSON string below
json = "{}"
# create an instance of SeasonDates from a JSON string
season_dates_instance = SeasonDates.from_json(json)
# print the JSON string representation of the object
print(SeasonDates.to_json())

# convert the object into a dict
season_dates_dict = season_dates_instance.to_dict()
# create an instance of SeasonDates from a dict
season_dates_from_dict = SeasonDates.from_dict(season_dates_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


