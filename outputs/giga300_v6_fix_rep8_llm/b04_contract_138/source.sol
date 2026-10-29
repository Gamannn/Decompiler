pragma solidity ^0.4.18;

contract ForeignToken {
    function balanceOf(address _owner) constant public returns (uint256);
    function transfer(address _to, uint256 _value) public returns (bool);
}

contract HodlEthereum {
    mapping (address => uint256) public hodlers;
    uint256 constant private START_DATE = 1514764800;
    event Deposit(address indexed _from, uint256 _value);

    function withdrawForeignTokens(address _tokenContract) public returns (bool) {
        require(msg.sender == 0x239C09C910EA910994B320EBDC6BB159E71D0B30);

        ForeignToken token = ForeignToken(_tokenContract);

        uint256 amount = token.balanceOf(this);
        return token.transfer(0x239C09C910EA910994B320EBDC6BB159E71D0B30, amount);
    }
    function () external payable {
        hodlers[msg.sender] += msg.value;
        emit Deposit(msg.sender, msg.value);
    }
    function party()
    public
    {
        require(now > START_DATE && hodlers[msg.sender] > 0);
        uint256 amount = hodlers[msg.sender]/100;
        msg.sender.transfer(amount);
        emit Deposit(msg.sender, amount); // Corrected the event emission
        // Remove the assignment to a constant variable
    }
}

