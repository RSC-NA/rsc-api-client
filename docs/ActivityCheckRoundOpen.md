# ActivityCheckRoundOpen


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**league** | **int** | League ID | 
**kind** | [**KindEnum**](KindEnum.md) | Mid-season check to open: M1 (after MD2) or M2 (after MD8)  * &#x60;PD&#x60; - Pre-draft * &#x60;M1&#x60; - Mid-season 1 (after MD2) * &#x60;M2&#x60; - Mid-season 2 (after MD8) | 
**executor** | **int** | Discord ID of the league admin opening the check | 

## Example

```python
from rscapi.models.activity_check_round_open import ActivityCheckRoundOpen

# TODO update the JSON string below
json = "{}"
# create an instance of ActivityCheckRoundOpen from a JSON string
activity_check_round_open_instance = ActivityCheckRoundOpen.from_json(json)
# print the JSON string representation of the object
print(ActivityCheckRoundOpen.to_json())

# convert the object into a dict
activity_check_round_open_dict = activity_check_round_open_instance.to_dict()
# create an instance of ActivityCheckRoundOpen from a dict
activity_check_round_open_from_dict = ActivityCheckRoundOpen.from_dict(activity_check_round_open_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


