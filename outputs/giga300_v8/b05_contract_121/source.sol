pragma solidity ^0.4.18;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {
        if (a == 0) {
            return 0;
        }
        uint256 c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        assert(c >= a);
        return c;
    }
}

contract Token {

    function balanceOf(address _owner) public constant returns (uint256 balance);

    function transfer(address _to, uint256 _value) public returns (bool success);

}

contract Crowdsale {
    using SafeMath for uint256;
    address public admin;
    uint public startTime;
    uint public totalDistributed;
    uint public currentBalance;
    Token public tokenReward;
    address public creator;
    address public ethWallet;
    address public ethWallet2;
    string public campaignUrl = "https://crowdsale.ethereum.org";
    uint public exchangeRate = 1000;
    uint public version = 1;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    event GoalReached(uint amountRaised);
    event FundTransfer(address backer, uint amount, bool isContribution);
    modifier onlyAdmin() {
        require(msg.sender == admin);
        _;
    }

    function ethWithdraw() onlyAdmin public {
        uint amount = address(this).balance;
        require(amount > 0);
        currentBalance = 0;
        ethWallet.transfer(amount);
        FundTransfer(ethWallet, amount, false);
    }
    function transferAdminship(address newAdmin) onlyAdmin public {
        require(newAdmin != address(0));
        admin = newAdmin;
        emit OwnershipTransferred(admin, newAdmin);
    }
    function tokenWithdraw(address _addr) public onlyAdmin {
        require(_addr != address(0));
        uint256 remanentTokens = tokenReward.balanceOf(this);
        require(remanentTokens > 0);
        tokenReward.transfer(_addr,remanentTokens);
        FundTransfer(_addr, remanentTokens, false);
    }
    function exchange() payable public {
        require(tokenReward.balanceOf(this) > 0);
        require(msg.value <= 1 finney);

        uint tokens = msg.value.div(exchangeRate);

        require(tokens < tokenReward.balanceOf(this));

        currentBalance = currentBalance.add(msg.value);
        totalDistributed = totalDistributed.add(tokens);
        tokenReward.transfer(msg.sender, tokens);

        emit FundTransfer(msg.sender, tokens, true);
    }
    function () external payable {
        exchange();
    }
}

