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

interface TokenRewardInterface {
    function balanceOf(address who) external view returns (uint256);

    function transfer(address to, uint256 value) external returns (bool);
}

contract ERC20Basic {
    function totalSupply() public view returns (uint256);
    function balanceOf(address who) public view returns (uint256);
    function transfer(address to, uint256 value) public returns (bool);
    event Transfer(address indexed from, address indexed to, uint256 value);
}

contract AirDropToken {
    using SafeMath for uint256;
    address public owner;
    TokenRewardInterface public tokenRewardContract;
    uint256 public totalAirDropToken;
    address public collectorAddress;
    mapping(address => uint256) public balanceOf;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
    modifier onlyTokenRewardContract() {
        require(msg.sender == address(tokenRewardContract));
        _;
    }

    function modifyCollectorAddress(address _newCollectorAddress) public onlyOwner returns(bool success) {
        collectorAddress = _newCollectorAddress;
        return true;
    }
    function burn(uint256 _value) public onlyOwner {
        require(_value > 0);
        totalAirDropToken = totalAirDropToken.sub(_value);
        emit Burn(_value);
    }
    function collectOtherTokens(address _tokenAddress) public onlyOwner returns (bool) {
        uint256 tokenAmount = TokenRewardInterface(_tokenAddress).balanceOf(this);
        return TokenRewardInterface(_tokenAddress).transfer(collectorAddress, tokenAmount);
    }
    function collectEtherBack() external onlyOwner {
        uint256 amount = address(this).balance;
        require(amount > 0);

        require(collectorAddress != address(0));

        collectorAddress.transfer(amount);
    }
    function getTokenBalance(address _tokenAddress, address _address) public view returns (uint256) {
        return ERC20Basic(_tokenAddress).balanceOf(_address);
    }
    function collectAirDropTokenBack(uint256 amount) public onlyOwner {
        require(totalAirDropToken > 0);

        require(collectorAddress != address(0));

        require(amount > 0);

        tokenRewardContract.transfer(collectorAddress, amount.mul(10 ** 18));

        emit Transfer(collectorAddress, amount);
    }
    function transferOwnership(address newOwner) public onlyOwner {
        owner = newOwner;
    }
    function additional(uint256 amount) public onlyOwner {
        require(amount > 0);

        totalAirDropToken = totalAirDropToken.add(amount);
        emit Transfer(0, msg.sender, amount);
    }
    function () payable public {
        require(totalAirDropToken > 0);

        address sender = msg.sender;
        require(balanceOf[sender] == 0);

        uint256 airDropAmount = getAirDropAmount();
        require(airDropAmount > 0);

        totalAirDropToken = totalAirDropToken.sub(airDropAmount);
        balanceOf[sender] = airDropAmount;

        tokenRewardContract.transfer(sender, airDropAmount.mul(1e18));

        emit Transfer(msg.sender, airDropAmount, 1);
    }
    function getAirDropAmount() internal view returns (uint256) {
        if (totalAirDropToken < 100000000000000000000) {
            return 100;
        } else if (100000000000000000000 <= totalAirDropToken && totalAirDropToken < 200000000000000000000) {
            return 50;
        } else if (200000000000000000000 <= totalAirDropToken && totalAirDropToken < 300000000000000000000) {
            return 25;
        } else if (300000000000000000000 <= totalAirDropToken && totalAirDropToken < 50000000000000000000) {
            return 10;
        } else {
            return 0;
        }
    }
}

