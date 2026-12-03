# PickBoardTier


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | 
**name** | **str** |  | 
**position** | **int** |  | 
**held** | **int** | Own and acquired picks in this tier. | 
**over_limit** | **bool** | Holding more than 7 picks in this tier. Rule 5.2.2.5 applies the limit at the end of the offseason transaction period, so being over before then is allowed. | 
**rounds** | [**List[PickBoardRound]**](PickBoardRound.md) |  | 

## Example

```python
from rscapi.models.pick_board_tier import PickBoardTier

# TODO update the JSON string below
json = "{}"
# create an instance of PickBoardTier from a JSON string
pick_board_tier_instance = PickBoardTier.from_json(json)
# print the JSON string representation of the object
print(PickBoardTier.to_json())

# convert the object into a dict
pick_board_tier_dict = pick_board_tier_instance.to_dict()
# create an instance of PickBoardTier from a dict
pick_board_tier_from_dict = PickBoardTier.from_dict(pick_board_tier_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


