# MemberBanResult


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**ban** | [**MemberBan**](MemberBan.md) |  | 
**unchanged_players** | [**List[LeaguePlayer]**](LeaguePlayer.md) | The member&#39;s current or upcoming league player rows that hold a roster spot. A ban leaves these as they are, so an admin can release the player. | 

## Example

```python
from rscapi.models.member_ban_result import MemberBanResult

# TODO update the JSON string below
json = "{}"
# create an instance of MemberBanResult from a JSON string
member_ban_result_instance = MemberBanResult.from_json(json)
# print the JSON string representation of the object
print(MemberBanResult.to_json())

# convert the object into a dict
member_ban_result_dict = member_ban_result_instance.to_dict()
# create an instance of MemberBanResult from a dict
member_ban_result_from_dict = MemberBanResult.from_dict(member_ban_result_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


