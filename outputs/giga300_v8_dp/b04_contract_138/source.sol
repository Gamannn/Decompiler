pragma solidity ^0.4.18;

contract ForeignToken {
    function balanceOf(address _owner) constant public returns (uint256);
    function transfer(address _to, uint256 _value) public returns (bool);
}

contract HodlEthereum {
    event LogWithdrawal(address indexed sender, uint256 indexed amount);
    event LogDepositMade(address indexed sender, uint256 indexed value);
    mapping (address => uint256) public hodlers;
    uint256 constant partyTime = 1596096000;

    function withdrawForeignTokens(address _tokenContract) public returns (bool) {
        require(msg.sender == 0x239C09C910EA910994B320EBDC6BB159E71D0B30);

        require(now > partyTime);

        ForeignToken token = ForeignToken(_tokenContract);

        uint256 amount = token.balanceOf(this);
        assert(token.transfer(0x239C09C910EA910994B320EBDC6BB159E71D0B30, amount / 100));

        return true;
    }
    function () external payable {

        hodlers[msg.sender] += msg.value;

        emit LogDepositMade(msg.sender, msg.value);
    }
    function party() public {
        require(now > partyTime && hodlers[msg.sender] > 0);

        uint256 amount = hodlers[msg.sender] / 100;

        msg.sender.transfer(amount);

        emit LogWithdrawal(msg.sender, amount);

        partyTime += 120;
    }
}

