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

contract ShitToken {
    using SafeMath for uint256;
    string public name = "SHIT";
    string public symbol = "SHIT";
    uint8 public decimals = 18;
    uint256 public totalSupply = 100000000000000000000000000;
    mapping(address => uint256) public balanceOf;
    mapping(address => mapping(address => uint256)) public allowance;
    address public owner;
    uint256 public earnedEthWei = 0;
    uint256 public soldShitWei = 0;
    uint256 public nextRoundReserve = 0;
    address public bank1;
    address public bank2;
    uint256 public bank1Val = 0;
    uint256 public bank2Val = 0;
    uint256 public bankValReserve = 0;
    IcoState public icoState = IcoState.Starting;
    enum IcoState { Starting, Running, Stopped }
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function () payable public {
        uint256 ethValue = msg.value;
        uint256 tokenAmount = ethValue;
        uint256 halfEth = ethValue / 2;
        uint256 totalTokensToMint = tokenAmount;

        if(icoState == IcoState.Running && soldShitWei < totalSupply / 2){
            balanceOf[msg.sender] += ethValue;
            soldShitWei += ethValue;
        }else{
            revert();
        }

        emit Transfer(msg.sender, 0x0, 0);

        earnedEthWei += ethValue;
        nextRoundReserve += halfEth;
        bankValReserve += halfEth;
        uint256 newTotalSupply = totalSupply.add(totalTokensToMint);
        totalSupply = newTotalSupply;
    }
    function approve(address spender, uint256 value) public returns (bool success) {
        require(value == 0 || (allowance[msg.sender][spender] == 0));
        allowance[msg.sender][spender] = value;
        emit Approval(msg.sender, spender, value);
        return true;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        var _allowance = allowance[_from][msg.sender];

        balanceOf[_from] = balanceOf[_from].sub(_value);
        balanceOf[_to] = balanceOf[_to].add(_value);
        allowance[_from][msg.sender] = _allowance.sub(_value);
        Transfer(_from, _to, _value);
        return true;
    }
    function decreaseApproval(address _spender, uint _subtractedValue) public returns (bool) {
        uint oldValue = allowance[msg.sender][_spender];
        if (_subtractedValue > oldValue) {
            allowance[msg.sender][_spender] = 0;
        } else {
            allowance[msg.sender][_spender] = oldValue.sub(_subtractedValue);
        }
        Approval(msg.sender, _spender, allowance[msg.sender][_spender]);
        return true;
    }
    function withdrawEther() external {
        require(msg.sender == bank1 || msg.sender == bank2);

        if (msg.sender == bank1) {
            bank1.transfer(bank1Val);
            bank1Val = 0;
        } else if (msg.sender == bank2) {
            bank2.transfer(bank2Val);
            bank2Val = 0;
        }
    }
    function stopIco() onlyOwner public {
        icoState = IcoState.Stopped;
    }
    function startIco() onlyOwner public {
        icoState = IcoState.Running;
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        balanceOf[msg.sender] = balanceOf[msg.sender].sub(_value);
        balanceOf[_to] = balanceOf[_to].add(_value);
        Transfer(msg.sender, _to, _value);
        return true;
    }
    function increaseApproval(address _spender, uint _addedValue) public returns (bool) {
        allowance[msg.sender][_spender] = allowance[msg.sender][_spender].add(_addedValue);
        Approval(msg.sender, _spender, allowance[msg.sender][_spender]);
        return true;
    }
    function setBank(address newBank1, address newBank2) public onlyOwner {
        require(bank1 == 0x0);
        require(bank2 == 0x0);
        require(newBank1 != 0x0);
        require(newBank2 != 0x0);

        bank1 = newBank1;
        bank2 = newBank2;

        balanceOf[newBank1] = 100000000000000000000000000;
        balanceOf[newBank2] = 100000000000000000000000000;
    }
}

