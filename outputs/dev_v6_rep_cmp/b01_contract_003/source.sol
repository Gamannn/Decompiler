pragma solidity ^0.5.16;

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

interface ERC20Interface {
    function balanceOf(address who) external view returns (uint256);

    function transferFrom(address from, address to, uint256 value) external returns (bool);
}

contract DGDHolder {
    using SafeMath for uint256;
    uint256 public weiPerNanoDGD;
    bool public isInitialized;
    address payable public owner;
    address public dgdTokenContract;
    event Burn(address indexed _from, uint256 _value);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }

    function init(uint256 _weiPerNanoDGD, address _dgdTokenContract) public returns(bool success) {
        require(dgdTokenContract == msg.sender);
        require(!isInitialized, "contract is already initialized");
        require(_weiPerNanoDGD > 0, "rate cannot be zero");

        require(_dgdTokenContract != address(0), "address cannot be zero");

        weiPerNanoDGD = _weiPerNanoDGD;
        dgdTokenContract = _dgdTokenContract;
        isInitialized = true;
        return true;
    }
    function () external payable {}
    function burn() public returns(bool success){
        require(isInitialized, "contract is not initialized");
        uint256 nanoDGDAmount = ERC20Interface(dgdTokenContract).balanceOf(msg.sender);
        uint256 weiAmount = nanoDGDAmount.mul(weiPerNanoDGD);
        require(address(this).balance >= weiAmount, "#");

        require(ERC20Interface(dgdTokenContract).transferFrom(msg.sender, address(0), nanoDGDAmount), "%");
        msg.sender.transfer(weiAmount);
        emit Burn(msg.sender, nanoDGDAmount);
    }
}

