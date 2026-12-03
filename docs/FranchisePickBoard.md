# FranchisePickBoard


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**season** | [**PickBoardSeason**](PickBoardSeason.md) |  | 
**franchise** | [**PickBoardFranchise**](PickBoardFranchise.md) |  | 
**own** | **int** |  | 
**acquired** | **int** |  | 
**traded_away** | **int** |  | 
**tiers** | [**List[PickBoardTier]**](PickBoardTier.md) |  | 

## Example

```python
from rscapi.models.franchise_pick_board import FranchisePickBoard

# TODO update the JSON string below
json = "{}"
# create an instance of FranchisePickBoard from a JSON string
franchise_pick_board_instance = FranchisePickBoard.from_json(json)
# print the JSON string representation of the object
print(FranchisePickBoard.to_json())

# convert the object into a dict
franchise_pick_board_dict = franchise_pick_board_instance.to_dict()
# create an instance of FranchisePickBoard from a dict
franchise_pick_board_from_dict = FranchisePickBoard.from_dict(franchise_pick_board_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


