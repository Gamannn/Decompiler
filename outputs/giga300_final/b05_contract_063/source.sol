pragma solidity ^0.4.18;

interface token {

    function transferFrom(address _from, address _to, uint256 _value) public;
}

contract Crowdsale {
    address public owner;
    uint256 public amountRaised;
    uint256 public amountRaisedPhase;
    uint256 public price;
    token public tokenReward;
    mapping(address => uint256) public balanceOf;
    event GoalReached(uint256 goal);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function destroy() public onlyOwner {
        selfdestruct(owner);
    }
    function destroyAndSend(address beneficiary) public onlyOwner {
        selfdestruct(beneficiary);
    }
    function safeWithdrawal() public onlyOwner {
        uint256 amountToSend = amountRaisedPhase;
        amountRaisedPhase = 0;
        GoalReached(amountToSend);
        owner.transfer(amountToSend);
    }
    function () payable public {
        uint256 amount = msg.value;
        balanceOf[msg.sender] = safeAdd(balanceOf[msg.sender], amount);
        amountRaised = safeAdd(amountRaised, amount);
        amountRaisedPhase = safeAdd(amountRaisedPhase, amount);

        tokenReward.transferFrom(owner, msg.sender, safeDiv(amount,price));
        Transfer(this, msg.sender, amount / price);
    }
    function safeAdd(uint256 x, uint256 y) internal pure returns(uint256) {
        uint256 z = x + y;
        assert(z >= x && z >= y);
        return z;
    }
    function safeDiv(uint256 x, uint256 y) internal pure returns (uint256) {
        assert(y > 0);
        uint256 z = x / y;
        assert(x == y * z + x % y);
        return z;
    }
}

