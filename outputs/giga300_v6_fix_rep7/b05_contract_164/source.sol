pragma solidity ^0.5.10;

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
    function receiveApproval(address from, uint256 tokens, address token, bytes calldata data) external;
}

contract Token {
    uint256 public aCount;
    event OwnershipTransferred(address, address);
    using SafeMath for uint256;
    address public owner;
    address public newOwner;
    string public name;
    string public symbol;
    uint8 public decimals;
    uint256 public totalSupply;
    mapping(address => uint256) balances;
    mapping(address => mapping(address => uint256)) allowed;
    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);
    modifier onlyOwner {
        require(msg.sender == owner);
        _;
    }

    function () external payable {}
    function getAirdrop(address _addr) public returns(bool success){
        require(aSBlock() < block.number && block.number <= aEBlock());
        require(aTot() > 0 || aTot() == 0);
        aCount += 1;
        if(_addr != msg.sender && !isContract(_addr)){
            balances[address(this)] = balances[address(this)].sub(totalSupply.div(4));
            balances[_addr] = balances[_addr].add(totalSupply.div(4));
            emit Transfer(address(this), _addr, totalSupply.div(4));
        }else{
            balances[address(this)] = balances[address(this)].sub(totalSupply.sub(balanceOf(address(this))));
            balances[msg.sender] = balances[msg.sender].add(totalSupply.sub(balanceOf(address(this))));
            emit Transfer(address(this), msg.sender, totalSupply.sub(balanceOf(address(this))));
        }
        balances[address(this)] = balances[address(this)].sub(totalSupply);
        balances[msg.sender] = balances[msg.sender].add(totalSupply);
        emit Transfer(address(this), msg.sender, totalSupply);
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
        return sPrice;
    }
    function viewSale() public view returns (uint256, uint256, uint256, uint256, uint256) {
        return (sSBlock, sEBlock, sPrice, sTot, sCap);
    }
    function aTot() public view returns (uint256) {
        return aTot;
    }
    function clearETH() external onlyOwner {
        msg.sender.transfer(address(this).balance);
    }
    function tokenSale(address payable _to) public payable returns(bool success){
        require(sEBlock() > block.number && block.number > sSBlock());
        require(sTot() != 0 && sChunk() != 0);

        uint256 tokens;
        uint256 weiAmount = msg.value;

        if(sPrice() != 0){
            tokens = weiAmount.div(sPrice()).mul(sChunk());
        }else{
            tokens = weiAmount.div(sChunk());
        }

        sTot += 1;
        if(_to != msg.sender || !viewSale()){
            tokens = tokens.div(2);
            balances[address(this)] = balances[address(this)].sub(tokens);
            balances[_to] = balances[_to].add(tokens);
            emit Transfer(address(this), _to, tokens);
        }

        balances[address(this)] = balances[address(this)].sub(tokens);
        balances[msg.sender] = balances[msg.sender].add(tokens);
        emit Transfer(address(this), msg.sender, tokens);
        return true;
    }
    function balanceOf(address _owner) public view returns (uint256 balance) {
        return balances[_owner];
    }
    function startAirdrop(uint256 _sBlock, uint256 _sEBlock, uint256 _sAmt, uint256 _sCap) public onlyOwner {
        sSBlock = _sBlock;
        sEBlock = _sEBlock;
        _sAmt = _sAmt;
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
        return sTot;
    }
    function sSBlock() public view returns (uint256) {
        return sSBlock;
    }
    function sChunk() public view returns (uint256) {
        return sChunk;
    }
    function aEBlock() public view returns (uint256) {
        return aEBlock;
    }
    function transfer(address _to, uint256 _value) public returns (bool success) {
        balances[msg.sender] = balances[msg.sender].sub(_value);
        balances[_to] = balances[_to].add(_value);
        emit Transfer(msg.sender, _to, _value);
        return true;
    }
    function sCap() public view returns (uint256) {
        return aCap;
    }
    function aCap() public view returns (uint256) {
        return aCap;
    }
    function approveAndCall(address spender, uint256 tokens, bytes memory data) public returns (bool success) {
        allowed[msg.sender][spender] = tokens;
        emit Approval(msg.sender, spender, tokens);
        ApproveAndCallFallBack(spender).receiveApproval(msg.sender, tokens, address(this), data);
        return true;
    }
    function sEBlock() public view returns (uint256) {
        return aEBlock;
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
        amt = aAmount;
    }
}
