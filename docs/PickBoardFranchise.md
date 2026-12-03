# PickBoardFranchise


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 
**name** | **str** |  | 
**prefix** | **str** |  | 

## Example

```python
from rscapi.models.pick_board_franchise import PickBoardFranchise

# TODO update the JSON string below
json = "{}"
# create an instance of PickBoardFranchise from a JSON string
pick_board_franchise_instance = PickBoardFranchise.from_json(json)
# print the JSON string representation of the object
print(PickBoardFranchise.to_json())

# convert the object into a dict
pick_board_franchise_dict = pick_board_franchise_instance.to_dict()
# create an instance of PickBoardFranchise from a dict
pick_board_franchise_from_dict = PickBoardFranchise.from_dict(pick_board_franchise_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


