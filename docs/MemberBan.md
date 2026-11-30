# MemberBan


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | [optional] [readonly] 
**member** | [**SimpleMember**](SimpleMember.md) |  | [optional] [readonly] 
**kind** | [**BanKindEnum**](BanKindEnum.md) |  | [optional] [readonly] 
**note** | **str** |  | [optional] [readonly] 
**banned_at** | **datetime** |  | [optional] [readonly] 
**expires_at** | **datetime** | Empty for a permanent ban. | [optional] [readonly] 
**banned_by** | [**SimpleMember**](SimpleMember.md) |  | [optional] [readonly] 
**lifted_at** | **datetime** |  | [optional] [readonly] 
**lifted_by** | [**SimpleMember**](SimpleMember.md) |  | [optional] [readonly] 
**lift_note** | **str** |  | [optional] [readonly] 
**state** | [**BanStateEnum**](BanStateEnum.md) |  | [optional] [readonly] 

## Example

```python
from rscapi.models.member_ban import MemberBan

# TODO update the JSON string below
json = "{}"
# create an instance of MemberBan from a JSON string
member_ban_instance = MemberBan.from_json(json)
# print the JSON string representation of the object
print(MemberBan.to_json())

# convert the object into a dict
member_ban_dict = member_ban_instance.to_dict()
# create an instance of MemberBan from a dict
member_ban_from_dict = MemberBan.from_dict(member_ban_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


