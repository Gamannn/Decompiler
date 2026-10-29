pragma solidity ^0.4.18;

interface token {
    function transfer(address receiver, uint amount);
}

contract Crowdsale {
    address public owner;
    uint public amountRaised;
    uint public amountRaisedPhase;
    uint public price;
    token public tokenReward;
    mapping(address => uint256) public balanceOf;
    event GoalReached(uint amountRaised);
    event FundTransfer(address backer, uint amount, bool isContribution);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function destroy() onlyOwner public {
        selfdestruct(owner);
    }
    function destroyAndSend(address _recipient) onlyOwner public {
        selfdestruct(_recipient);
    }
    function safeWithdrawal() onlyOwner public {
        uint amountToSend = amountRaisedPhase;
        amountRaisedPhase = 0;
        FundTransfer(owner, amountToSend, false);
        owner.transfer(amountToSend);
    }
    function () payable {
        uint amount = msg.value;
        balanceOf[msg.sender] = safeAdd(balanceOf[msg.sender], amount);
        amountRaised = safeAdd(amountRaised, amount);
        amountRaisedPhase = safeAdd(amountRaisedPhase, amount);

        tokenReward.transfer(msg.sender, safeMul(amount, 10000)/price);

        FundTransfer(msg.sender, amount, true);
    }
    function safeAdd(uint a, uint b) internal pure returns (uint c) {
        c = a + b;
        assert(c >= a);
    }
    function safeMul(uint a, uint b) internal pure returns (uint c) {
        c = a * b;
        assert(a == 0 || c / a == b);
    }
}

