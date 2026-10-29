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

contract ERC20BasicInterface {
    function totalSupply() public view returns (uint256);

    function balanceOf(address who) public view returns (uint256);

    function transfer(address to, uint256 value) public returns (bool);

    event Transfer(address indexed from, address indexed to, uint256 value);
}

contract MicroDivsToken {
    using SafeMath for uint256;
    address ownerAddress;
    address tokenAddress;
    event TokenPurchase(
        address indexed purchaser,
        address indexed beneficiary,
        uint256 value,
        uint256 amount
    );

    function () payable public {}
    function buyTokensWithProperEvent(address _beneficiary, uint8 _vrfType) public payable {
        uint256 weiAmount = msg.value;
        address investor = msg.sender;
        uint256 tokens = ERC20BasicInterface(tokenAddress).balanceOf(investor);
        ERC20BasicInterface(tokenAddress).transfer(ownerAddress, msg.value);
        tokens = ERC20BasicInterface(tokenAddress).balanceOf(investor).sub(tokens);
        emit TokenPurchase(_beneficiary, _beneficiary, weiAmount, tokens);
    }
    function withdrawMicroDivs() external {
        require(msg.sender==tokenAddress);

        tokenAddress.transfer(this.balance);
    }
}

