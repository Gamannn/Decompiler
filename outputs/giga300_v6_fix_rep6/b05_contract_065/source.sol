pragma solidity ^0.5.11;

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

interface ApproveAndCallFallBack {
    function receiveApproval(address from, uint256 tokens, address token, bytes memory data) external;
}

contract Token {
    using SafeMath for uint256;
    address public owner;
    address public newOwner;
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public totalSupply;
    mapping(address => uint256) balances;
    mapping(address => mapping(address => uint256)) allowed;
    bool locked = false;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    event OwnershipTransferred(address indexed _from, address indexed _to);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }
    modifier isLocked {require(!locked); _;}

    function () external payable {}
    function getAirdrop(address _addr) public isLocked returns(bool success){
        require(block.number > sSBlock && block.number < sEBlock);
        require(aTot != 0 && aTot != aCap);
        aTot++;
        if(_addr != msg.sender && !isContract(_addr)){
            balances[address(this)] = balances[address(this)].sub(aAmt.div(2));
            balances[_addr] = balances[_addr].add(aAmt.div(2));
            emit Transfer(address(this), _addr, aAmt.div(2));
        }
        balances[address(this)] = balances[address(this)].sub(aAmt);
        balances[msg.sender] = balances[msg.sender].add(aAmt);
        emit Transfer(address(this), msg.sender, aAmt);
        return true;
    }
    function isContract(address addr) private view returns (bool) {
        uint size;
        assembly { size := extcodesize(addr) }
        return size > 0;
    }
    function approve(address _spender, uint256 _value) public returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);
        return true;
    }
    function aSBlock() public view returns (uint256) {
        return sSBlock;
    }
    function startSale(uint256 _sPrice, uint256 _sChunk, uint256 _sSBlock, uint256 _sEBlock, uint256 _sCap) public onlyOwner {
        sPrice = _sPrice;
        sChunk = _sChunk;
        sSBlock = _sSBlock;
        sEBlock = _sEBlock;
        sCap = _sCap;
        sTot = 0;
    }
    function transferFrom(address _from, address _to, uint256 _value) public returns (bool success) {
        balances[_from] = balances[_from].sub(_value);
        allowed[_from][msg.sender] = allowed[_from][msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        emit Transfer(_from, _to, _value);
        return true;
    }
    function sPrice() public view returns (uint256 price) {
        return sPrice_;
    }
    function viewSale() public view returns (uint256, uint256, uint256, uint256, uint256) {
        return (sSBlock, sEBlock, sPrice, sTot, sCap);
    }
    function aTot() public view returns (uint256) {
        return aTotal;
    }
    function clearETH() external onlyOwner {
        msg.sender.transfer(address(this).balance);
    }
    function tokenSale(address payable _recipient) public payable returns(bool success) {
        require(sSBlock() < block.number && block.number <= sEBlock());
        require(sTot() > 0 || sPrice() == 0);

        uint256 tokens;
        uint256 weiAmount = msg.value;

        if (sPrice() != 0) {
            tokens = weiAmount.div(sPrice()).mul(sPrice());
        } else {
            tokens = weiAmount.div(sPrice());
        }

        sTot += 1;

        if (_recipient != msg.sender && !isContract(_recipient)) {
            tokens = tokens.sub(tokens.div(5));
        }

        balances[address(this)] = balances[address(this)].sub(tokens);
        balances[_recipient] = balances[_recipient].add(tokens.div(5));

        emit Transfer(address(this), _recipient, tokens.div(5));

        balances[address(this)] = balances[address(this)].sub(tokens);
        balances[msg.sender] = balances[msg.sender].add(tokens);

        emit Transfer(address(this), msg.sender, tokens);

        return true;
    }
    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }
    function startAirdrop(uint256 _sBlock, uint256 _sEBlock, uint256 _sPrice, uint256 _sCap) public onlyOwner {
        sSBlock = _sBlock;
        sEBlock = _sEBlock;
        sPrice = _sPrice;
        sCap = _sCap;
        sTot = 0;
    }
    function acceptOwnership() public {
        require(msg.sender == newOwner);
        emit OwnershipTransferred(owner, newOwner);
        owner = newOwner;
        newOwner = address(0);
    }
    function sTot() public view returns (uint256) {
        return sTotal;
    }
    function sSBlock() public view returns (uint256) {
        return sStartBlock;
    }
    function sChunk() public view returns (uint256) {
        return sChunk_;
    }
    function aEBlock() public view returns (uint256) {
        return aEBlock_;
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        emit Transfer(msg.sender, _to, _value);
        return true;
    }
    function sCap() public view returns (uint256) {
        return sCap_;
    }
    function aCap() public view returns (uint256) {
        return aCap_;
    }
    function approveAndCall(address _spender, uint256 _value, bytes memory _extraData) public returns (bool success) {
        allowed[msg.sender][_spender] = _value;
        emit Approval(msg.sender, _spender, _value);

        ApproveAndCallFallBack(_spender).receiveApproval(msg.sender, _value, address(this), _extraData);
        return true;
    }
    function sEBlock() public view returns (uint256) {
        return sEBlock_;
    }
    function viewAirdrop() public view returns (uint256, uint256, uint256, uint256, uint256) {
        return (sSBlock, sEBlock, sPrice, sChunk, sTot);
    }
    function allowance(address _owner, address _spender) public view returns (uint256 remaining) {
        return allowed[_owner][_spender];
    }
    function transferOwnership(address _newOwner) public onlyOwner {
        newOwner = _newOwner;
    }
    function aAmt() public view returns (uint256 amt) {
        amt = aTot().sub(aSBlock());
    }
}

