# PickBoardRound


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**round** | **int** |  | 
**picks** | [**List[PickBoardPick]**](PickBoardPick.md) |  | 

## Example

```python
from rscapi.models.pick_board_round import PickBoardRound

# TODO update the JSON string below
json = "{}"
# create an instance of PickBoardRound from a JSON string
pick_board_round_instance = PickBoardRound.from_json(json)
# print the JSON string representation of the object
print(PickBoardRound.to_json())

# convert the object into a dict
pick_board_round_dict = pick_board_round_instance.to_dict()
# create an instance of PickBoardRound from a dict
pick_board_round_from_dict = PickBoardRound.from_dict(pick_board_round_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


