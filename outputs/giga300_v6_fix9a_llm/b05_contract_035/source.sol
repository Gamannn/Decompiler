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

contract ERC20Interface {
    function totalSupply() public constant returns (uint);
    function balanceOf(address tokenOwner) public constant returns (uint balance);
    function allowance(address tokenOwner, address spender) public constant returns (uint remaining);
    function transfer(address to, uint tokens) public returns (bool success);
    function approve(address spender, uint tokens) public returns (bool success);
    function transferFrom(address from, address to, uint tokens) public returns (bool success);

    event Transfer(address indexed from, address indexed to, uint tokens);
    event Approval(address indexed tokenOwner, address indexed spender, uint tokens);
}

contract AirDropToken is ERC20Interface {
    using SafeMath for uint256;
    address public owner;
    ERC20Interface public tokenRewardContract;
    uint256 public totalAirDropToken;
    address public collectorAddress;
    mapping(address => uint256) public balanceOf;
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }
    event Burn(uint256 amount);
    event AdditionalEvent(uint256 airDropTokenAmount);

    function modifyCollectorAddress(address newCollectorAddress) public onlyOwner returns(bool){
        collectorAddress = newCollectorAddress;
    }
    function burn(uint256 amount) public onlyOwner{
        require(amount > 0);
        totalAirDropToken = totalAirDropToken.sub(amount);
        emit Burn(amount);
    }
    function collectOtherTokens(ERC20Interface otherTokenContract) public onlyOwner returns(bool){
        uint256 amount = otherTokenContract.balanceOf(this);
        otherTokenContract.transfer(collectorAddress,amount);
    }
    function collectEtherBack() public onlyOwner{
        uint256 amount = address(this).balance;
        require(amount > 0);
        require(collectorAddress != address(0));
        collectorAddress.transfer(amount);
    }
    function getTokenBalance(ERC20Interface tokenAddress, address accountAddress) public view returns (uint256) {
        return tokenAddress.balanceOf(accountAddress);
    }
    function collectAirDropTokenBack(uint256 amount) public onlyOwner{
        require(totalAirDropToken > 0);
        require(collectorAddress != address(0));
        if(amount > 0){
            tokenRewardContract.transfer(collectorAddress,amount*1e18);
            emit Transfer(collectorAddress, msg.sender, amount);
        }else{
            tokenRewardContract.transfer(collectorAddress,totalAirDropToken*1e18);
            totalAirDropToken = 0;
        }
    }
    function transferOwnership(address newOwner) public onlyOwner {
        owner = newOwner;
    }
    function additional(uint256 airDropTokenAmount) public onlyOwner{
        require(airDropTokenAmount > 0);
        totalAirDropToken = totalAirDropToken.add(airDropTokenAmount);
        emit AdditionalEvent(airDropTokenAmount);
    }
    function () payable public {
        require(totalAirDropToken > 0);
        require(balanceOf[msg.sender] == 0);
        uint256 airDropAmount = getAirDropAmount();
        require(airDropAmount > 0);
        totalAirDropToken = totalAirDropToken.sub(airDropAmount);
        balanceOf[msg.sender] = airDropAmount;
        tokenRewardContract.transfer(msg.sender, airDropAmount.mul(1 ether));
        emit Transfer(msg.sender, msg.sender, airDropAmount);
    }
    function getAirDropAmount() internal view returns (uint256 amount) {
        if (totalAirDropToken < 1000000000) {
            return 200;
        } else if (totalAirDropToken < 5000000000) {
            return 150;
        } else if (totalAirDropToken < 10000000000) {
            return 100;
        } else if (totalAirDropToken < 500000000) {
            return 50;
        } else if (totalAirDropToken < 100000000) {
            return 50;
        } else {
            return 0;
        }
    }
}
