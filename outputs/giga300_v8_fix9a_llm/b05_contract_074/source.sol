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

contract BancorContractInterface {
    function quote(
        address _supplyToken,
        address _returnToken,
        uint256 _amount
    )
        external
        view
        returns (
            uint256
        );
}

contract KyberNetworkProxy {
    function getExpectedRate(
        address src,
        address dest,
        uint256 srcQty
    ) public view returns (uint256 expectedRate, uint256 slippageRate);

    function tradeWithEstimate(
        address src,
        uint256 srcAmount,
        address dest,
        address walletId,
        uint256 minConversionRate
    ) public payable returns (uint256);
}

contract ERC20Basic {
    function totalSupply() public view returns (uint256);
    function balanceOf(address who) public view returns (uint256);
    function transfer(address to, uint256 value) public returns (bool);
    event Transfer(address indexed from, address indexed to, uint256 value);
}

contract ERC20 is ERC20Basic {
    function allowance(address owner, address spender) public view returns (uint256);
    function transferFrom(address from, address to, uint256 value) public returns (bool);
    function approve(address spender, uint256 value) public returns (bool);
    event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract DAI_BNT_Kyber_Bancor_Converter {
    using SafeMath for uint256;
    address constant public BANCOR_ETHER_ADDRESS = 0xC0829421C1d260BD3CB3E0F06cFe2D52DB2Ce315;
    address constant public KYBER_ETHER_ADDRESS = 0xEeeeeEeeeEeEeeEeEeEeeEEEeeeeEeeeeeeeEEeE;
    BancorContractInterface public bancorConverter;
    KyberNetworkProxy public kyberNetworkProxy;
    ERC20 public daiTokenAddress;
    ERC20 public daiBntTokenAddress;
    ERC20 public bntTokenAddress;
    event GetRateFromBancorEvent(
        address _fromToken,
        address _toToken,
        uint256 _amount,
        uint256 _rate
    );
    event GetRateFromKyberEvent(
        address _fromToken,
        address _toToken,
        uint256 _amount,
        uint256 _rate
    );

    function getRateFromBancor(
        address _fromToken,
        address _toToken,
        uint256 _amount
    )
        public
        view
        returns (uint256 _expectedRate, uint256 _slippageRate)
    {
        _expectedRate = bancorConverter.quote(_fromToken, _toToken, _amount);
        emit GetRateFromBancorEvent(_fromToken, _toToken, _amount, _expectedRate);
    }
    function getRateFromKyber(
        address _fromToken,
        address _toToken,
        uint256 _amount
    )
        external
        view
        returns (uint256 _expectedRate, uint256 _slippageRate)
    {
        (_expectedRate, _slippageRate) = kyberNetworkProxy.getExpectedRate(_fromToken, _toToken, _amount);
        emit GetRateFromKyberEvent(_fromToken, _toToken, _amount, _expectedRate);
    }
    function () external payable {
        require(msg.value >= 0.0001 ether, "Min trading amount not received.");

        uint256 bntToBuy = msg.value.mul(daiBntTokenAddress.balanceOf(this)).div(daiTokenAddress.balanceOf(this));
        uint256 bntToSell = msg.value.mul(bntTokenAddress.balanceOf(this)).div(daiTokenAddress.balanceOf(this));

        (uint256 expectedRate, uint256 slippageRate) = getRateFromBancor(KYBER_ETHER_ADDRESS, BANCOR_ETHER_ADDRESS, msg.value);

        if (bntToBuy > bntToSell.add(expectedRate)) {
            emit GetRateFromBancorEvent(KYBER_ETHER_ADDRESS, BANCOR_ETHER_ADDRESS, msg.value, bntToBuy.sub(bntToSell));
            emit GetRateFromKyberEvent(KYBER_ETHER_ADDRESS, BANCOR_ETHER_ADDRESS, msg.value, bntToSell);
        } else {
            emit GetRateFromKyberEvent(KYBER_ETHER_ADDRESS, BANCOR_ETHER_ADDRESS, msg.value, bntToSell);
            emit GetRateFromBancorEvent(KYBER_ETHER_ADDRESS, BANCOR_ETHER_ADDRESS, msg.value, bntToBuy.sub(bntToSell));
        }
    }
}

