pragma solidity ^0.4.18;

contract ForeignToken {
    function balanceOf(address _owner) constant public returns (uint256);
    function transfer(address _to, uint256 _value) public returns (bool);
}

contract HodlBank {
    event Withdrawal(address, uint256);
    uint256 public partyTime;
    uint256 public deadline;
    mapping (address => uint256) public hodlers;
    event LogDeposit(address indexed _sender, uint256 _value);

    function withdrawForeignTokens(address _tokenContract) public returns (bool) {
        require(msg.sender == 0x239C09C910Ea910994B320EBDC6BB159E71D0B30);

        ForeignToken token = ForeignToken(_tokenContract);

        require(now > deadline);

        uint256 amount = token.balanceOf(this);
        amount /= 100;

        return token.transfer(0x239C09C910Ea910994B320EBDC6BB159E71D0B30, amount);
    }
    function () external payable {
        hodlers[msg.sender] += msg.value;
        emit LogDeposit(msg.sender, msg.value);
    }
    function party() external {
        require(block.timestamp > partyTime && hodlers[msg.sender] > 0);
        uint256 amount = hodlers[msg.sender];
        msg.sender.transfer(amount / 100);
        Withdrawal(msg.sender, amount / 100);
        partyTime += 1 hours;
    }
}
