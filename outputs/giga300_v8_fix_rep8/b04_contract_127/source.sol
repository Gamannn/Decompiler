pragma solidity ^0.4.18;

contract ForeignToken {
    function balanceOf(address _owner) constant public returns (uint256);
    function transfer(address _to, uint256 _value) public returns (bool);
}

contract HodlEthereum {
    mapping (address => uint256) public hodlers;
    uint256 constant private START_DATE = 1546300800;

    function withdrawForeignTokens(address _tokenContract) public returns (bool) {
        require(msg.sender == 0x239C09C910EA910994B320EBDC6BB159E71D0B30);

        ForeignToken token = ForeignToken(_tokenContract);

        if (now > START_DATE) {
            throw;
        }

        uint256 amount = token.balanceOf(this);
        return token.transfer(0x239C09C910EA910994B320EBDC6BB159E71D0B30, amount / 100);
    }
    function () external payable {
        hodlers[msg.sender] += msg.value;
        HodlEvent(msg.sender, msg.value);
    }
    function HodlEvent(address indexed hodler, uint256 value);
    function party() public {

        require(now > START_DATE && hodlers[msg.sender] > 0);

        uint256 amount = hodlers[msg.sender] / 100;
        hodlers[msg.sender] = 0;
        msg.sender.transfer(amount);
        PartyEvent(msg.sender, amount);
        START_DATE += 120;
    }
    function PartyEvent(address indexed hodler, uint256 value);
}

