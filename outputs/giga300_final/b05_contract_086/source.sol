pragma solidity ^0.4.24;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256 c) {
        if (a == 0) {
            return 0;
        }
        c = a * b;
        assert(c / a == b);
        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        return a / b;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        assert(b <= a);
        return a - b;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256 c) {
        c = a + b;
        assert(c >= a);
        return c;
    }
}

contract EtheroInvestment {
    using SafeMath for uint256;
    address public ethero;
    uint256 public investFund;
    uint256 public constant ReturnEthToEthero = 1000000000000000000;
    event Invest(address investor, uint256 amount);
    modifier onlyEthereo {
    	require(msg.sender == ethero);
    	_;
    }

    function () payable external {
    	investFund = investFund.add(msg.value);
    	emit Invest(msg.sender, msg.value);
    }
}

