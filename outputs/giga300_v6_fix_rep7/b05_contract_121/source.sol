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
    function balanceOf(address _owner) constant public returns (uint256 balance);
    function transfer(address _to, uint256 _value) public returns (bool success);
}

contract Crowdsale {
    using SafeMath for uint256;
    address public admin;
    uint256 public startTime;
    uint256 public totalDistributed;
    uint256 public currentBalance;
    Token public tokenReward;
    address public creator;
    address public ethWallet;
    address public ethWallet2;
    string public campaignUrl = "https://www.bitcoin.com";
    uint256 public exchangeRate = 10000;
    uint256 public version = 1;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    event TokenXfer(address to, uint256 value);
    modifier onlyAdmin() {
        require(msg.sender == admin);
        _;
    }

    function ethWithdraw() onlyAdmin public {
        require(this.balance > 0);
        uint256 amount = this.balance;
        currentBalance = 0;
        ethWallet.transfer(amount);
        EthXfer(ethWallet, amount);
    }
    function EthXfer(address _to, uint256 _amount) internal {
        EthXfer(_to, _amount);
    }
    function transferAdminship(address newAdmin) onlyAdmin public {
        require(newAdmin != address(0));
        admin = newAdmin;
        emit OwnershipTransferred(admin, newAdmin);
    }
    function tokenWithdraw(address beneficiary) onlyAdmin public {
        require(beneficiary != 0x0);

        uint256 amount = tokenReward.balanceOf(this);
        require(amount > 0);

        tokenReward.transfer(beneficiary, amount);
        emit TokenXfer(beneficiary, amount);
    }
    function exchange() payable public {
        require(tokenReward.balanceOf(this) > 0);
        require(msg.value <= 1 finney);

        uint256 amount = msg.value.div(exchangeRate);

        require(tokenReward.balanceOf(this) >= amount);

        currentBalance = currentBalance.add(msg.value);
        totalDistributed = totalDistributed.add(amount);

        tokenReward.transfer(msg.sender, amount);

        emit TokenXfer(msg.sender, amount);
    }
    function () payable public {
       doPurchase();
    }
    function doPurchase() internal {
        require(tokenReward.balanceOf(this) > 0);

        require(msg.value <= 1 finney);

        uint256 amount = msg.value.div(exchangeRate);

        require(amount < tokenReward.balanceOf(this));

        currentBalance = currentBalance.add(msg.value);
        totalDistributed = totalDistributed.add(amount);

        tokenReward.transfer(msg.sender, amount);

        emit TokenXfer(msg.sender, amount);
    }
}

