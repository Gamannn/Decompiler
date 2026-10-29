pragma solidity ^0.4.16;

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

    function balanceOf(address _owner) constant public returns (uint256);

    function transfer(address _to, uint256 _value) public returns (bool);

}

contract MicroDivsToken {
    using SafeMath for uint256;
    address ownerAddress;
    address tokenAddress;
    event EventBuyTokens(
        address indexed _investor,
        address indexed _tokenHolder,
        uint256 _value,
        uint256 _tokensAmount
    );

    function () payable public {}
    function buyTokensWithProperEvent(address _investor, uint8 _v) payable public {
        uint256 investorBalanceBefore = Token(tokenAddress).balanceOf(msg.sender);
        Token(tokenAddress).transfer(_investor, msg.value, _v);
        uint256 investorBalanceAfter = Token(tokenAddress).balanceOf(msg.sender);
        emit EventBuyTokens(msg.sender, _investor, msg.value, investorBalanceAfter - investorBalanceBefore);
    }
    function withdrawMicroDivs() external {
        require(msg.sender==tokenAddress);

        tokenAddress.transfer(this.balance);
    }
}

