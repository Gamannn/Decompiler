pragma solidity ^0.4.18;

contract BitCoinToken {
    string public name;
    string public symbol;
    uint256 public decimals;
    uint256 public totalSupply;
    uint256 public _totalSupply;
    uint256 public tokens;
    uint256 public oneEth;
    address public owner;
    bool public stopped;
    address public ethFundMain;
    mapping (address => uint256) public balanceOf;
    mapping (address => mapping (address => uint256)) allowed;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }
    modifier stopInEmergency {if (!stopped) _;}

    function () payable public {
        if ((msg.sender != owner && msg.value >= 0.000000000000000001 ether) && now <= icoEndDate() && stopped==false){
            tokens = _totalSupply * msg.value / oneEth;
            balanceOf[msg.sender] += tokens;
            balanceOf[owner] -= tokens;
            Transfer(owner, msg.sender, tokens);
        } else revert();
    }
    function transferFrom(address _from, address _to, uint256 _value) returns (bool success) {
        require(_to != 0x0);
        tokens = _value * 10 ** decimals;
        if (balanceOf[_from] >= tokens && allowed[_from][msg.sender] >= tokens && tokens >= 0){
            balanceOf[_from] -= tokens;
            allowed[_from][msg.sender] -= tokens;
            balanceOf[_to] += tokens;
            Transfer(_from, _to, tokens);
            return true;
        } else { revert(); }
    }
    function drain() onlyOwner public {
        ethFundMain.transfer(this.balance);
    }
    function PauseICO() onlyOwner public{
        stopped = true;
    }
}

