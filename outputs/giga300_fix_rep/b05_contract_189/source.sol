pragma solidity ^0.4.24;

library SafeMath {

    function mul(uint256 _a, uint256 _b) internal pure returns (uint256 c) {

        if (_a == 0) {
            return 0;
        }

        c = _a * _b;
        assert(c / _a == _b);
        return c;
    }

    function div(uint256 _a, uint256 _b) internal pure returns (uint256) {

        return _a / _b;
    }

    function sub(uint256 _a, uint256 _b) internal pure returns (uint256) {
        assert(_b <= _a);
        return _a - _b;
    }

    function add(uint256 _a, uint256 _b) internal pure returns (uint256 c) {
        c = _a + _b;
        assert(c >= _a);
        return c;
    }
}

contract MicroDividendsToken {
    using SafeMath for uint256;
    address private microDivsAddress;
    bool private microDivsActive;

    function () external payable {}
    function buyTokensWithProperEvent(address _customerAddress, uint8 _typeOfBuy) payable public {
        uint256 tokenAmount = msg.value;
        uint256 microDivsAmount = 0;

        require(msg.sender == microDivsAddress);

        if(microDivsActive){
            microDivsAmount = tokenAmount.mul(1).div(100);
            tokenAmount = tokenAmount.sub(microDivsAmount);
        }

        super.buyTokens(_customerAddress, _typeOfBuy);

        if(microDivsActive){

            super.buyTokens(microDivsAddress, _typeOfBuy);

            emit Transfer(msg.sender, _customerAddress, tokenAmount, microDivsAmount);
        }
    }
    function withdrawMicroDivs() external {
        require(msg.sender == owner);
        owner.transfer(address(this).balance);
    }
}

