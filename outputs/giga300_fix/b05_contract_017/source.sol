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

contract TokenSale {
    using SafeMath for uint256;
    address public owner;
    ERC20 public token = ERC20(0x8B0E368Af9D27252121205B1Db24D9E48F62B236);
    uint256 public sellPrice = 100000000000000000;
    uint256 public minLot = 1000000000000000000;
    address public payto1 = 0x4DF46817DC0E8DD69D7Da51B0E2347F5EFDB9671;
    address public payto2 = 0xD58F863De3BB877f24996291CC3C659B3550D58E;
    address public payto3 = 0x574C4dB1E399859753A09D65B6C5586429663701;
    uint256 constant public share1 = 500;
    uint256 constant public share2 = 100;
    uint256 constant public share3 = 5;
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    modifier onlyOwner() {
        require(msg.sender == owner);
        _;
    }
}

contract ERC20 {
    using SafeMath for uint256;
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public totalSupply;
    mapping(address => uint256) balances;
    mapping(address => mapping(address => uint256)) allowed;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event LogBuyToken(
        address indexed user,
        uint256 amount
    );

    function balanceOf(address _owner) public view returns (uint256 balance);
    function transfer(address _to, uint256 _value) public returns (bool success);
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success);
    function approve(address _spender, uint256 _value) public returns (bool success);
    function allowance(address _owner, address _spender) public view returns (uint256 remaining);
    function WithdrawEther(uint256 amount) public onlyOwner returns(bool){
        if(this.balance < amount){
            owner.transfer(amount);
            return true;
        }else{
            return false;
        }
    }
    function BuyToken() public payable {
        uint256 amount = msg.value / sellPrice;
        require(token.balanceOf(this) > amount);

        if (msg.value > sellPrice.mul(amount)){
            amount = msg.value.sub(sellPrice.mul(amount));
        }else{
            amount = 0;
        }

        if (amount > 0){
            msg.sender.transfer(amount);
        }

        token.transfer(msg.sender, amount);

        payto1.transfer(msg.value.mul(share1).div(1000));
        payto2.transfer(msg.value.mul(share2).div(1000));
        payto3.transfer(msg.value.mul(share3).div(1000));

        emit LogBuyToken(msg.sender, amount);
    }
    function SetPrice(uint256 newSellPrice) public onlyOwner {
        sellPrice = newSellPrice * 1 ether;
    }
    function WithdrawToken(uint256 amount) public onlyOwner returns(bool){
        return token.transfer(owner,amount);
    }
    function SetMinLot(uint256 _minLot) public onlyOwner {
        if (_minLot >= 5){
            minLot = _minLot;
        }else{
            revert();
        }
    }
    function transferOwnership(address newOwner) public onlyOwner {
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
    }
    function () payable public {
        buyToken();
    }
}

