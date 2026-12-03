# PickBoardPick


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 
**round** | **int** |  | 
**number** | **int** | Null until the draft order is set. | 
**status** | [**PickStatusEnum**](PickStatusEnum.md) |  | 
**origin** | **str** | Prefix of the franchise the pick started with. | 
**holder** | **str** | Prefix of the franchise holding the pick now. | 

## Example

```python
from rscapi.models.pick_board_pick import PickBoardPick

# TODO update the JSON string below
json = "{}"
# create an instance of PickBoardPick from a JSON string
pick_board_pick_instance = PickBoardPick.from_json(json)
# print the JSON string representation of the object
print(PickBoardPick.to_json())

# convert the object into a dict
pick_board_pick_dict = pick_board_pick_instance.to_dict()
# create an instance of PickBoardPick from a dict
pick_board_pick_from_dict = PickBoardPick.from_dict(pick_board_pick_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


