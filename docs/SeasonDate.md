# SeasonDate


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**key** | **str** | Stable per rule; an admin-entered event is event_&lt;id&gt; | 
**phase** | [**CalendarPhaseEnum**](CalendarPhaseEnum.md) |  | 
**at** | **datetime** | Null when an input the date needs is not stored yet | 
**all_day** | **bool** | The date matters, not the time, which is midnight | 
**tier** | **str** | Set on a per-tier date | 
**rule** | **str** | Rulebook section, such as 5.9.1.1 | 
**label** | **str** |  | 
**source** | [**DateSourceEnum**](DateSourceEnum.md) |  | 

## Example

```python
from rscapi.models.season_date import SeasonDate

# TODO update the JSON string below
json = "{}"
# create an instance of SeasonDate from a JSON string
season_date_instance = SeasonDate.from_json(json)
# print the JSON string representation of the object
print(SeasonDate.to_json())

# convert the object into a dict
season_date_dict = season_date_instance.to_dict()
# create an instance of SeasonDate from a dict
season_date_from_dict = SeasonDate.from_dict(season_date_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


