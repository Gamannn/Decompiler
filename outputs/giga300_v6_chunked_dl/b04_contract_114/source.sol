pragma solidity ^0.5.11;

library SafeMath {

    function mul(uint256 a, uint256 b) internal pure returns (uint256) {

        if (a == 0) {
            return 0;
        }

        uint256 c = a * b;
        require(c / a == b);

        return c;
    }

    function div(uint256 a, uint256 b) internal pure returns (uint256) {

        require(b > 0);
        uint256 c = a / b;

        return c;
    }

    function sub(uint256 a, uint256 b) internal pure returns (uint256) {
        require(b <= a);
        uint256 c = a - b;

        return c;
    }

    function add(uint256 a, uint256 b) internal pure returns (uint256) {
        uint256 c = a + b;
        require(c >= a);

        return c;
    }

    function mod(uint256 a, uint256 b) internal pure returns (uint256) {
        require(b != 0);
        return a % b;
    }
}

contract Token {
    using SafeMath for uint256;
    address private _owner;
    address private newOwner;
    uint256 public totalSupply;
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 constant public rate = 1000000000000000000;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) public allowance;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyOwner() {
        require(msg.sender == _owner);
        _;
    }
    modifier onlyNewOwner(){
        require(msg.sender==newOwner);
        _;
    }

    function approve(address spender, uint256 value) public returns (bool success) {
        allowance[msg.sender][spender] = value;
        emit Approval(msg.sender, spender, value);
        return true;
    }
    function acceptOwnership()public onlyNewOwner{
        _owner=newOwner;
    }
    function sell(uint amount)public returns(bool){
        require(amount>0&&amount<=balanceOf[msg.sender]&&amount*block.number<=address(this).balance);
        balanceOf[msg.sender]-=amount;
        totalSupply-=amount;
        uint weiAmount = amount*block.number/100;
        msg.sender.transfer(amount*block.number-weiAmount);
        _owner.transfer(weiAmount);
        return true;
    }
}

